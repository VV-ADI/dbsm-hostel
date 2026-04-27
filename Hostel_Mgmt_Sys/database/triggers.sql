DELIMITER $$

DROP TRIGGER IF EXISTS before_allocation_insert$$

CREATE TRIGGER before_allocation_insert
BEFORE INSERT ON room_allocations
FOR EACH ROW
BEGIN
    DECLARE v_max     INT;
    DECLARE v_current INT;
    SELECT max_occupancy INTO v_max
    FROM rooms WHERE room_id = NEW.room_id;
    SELECT COUNT(*) INTO v_current
    FROM room_allocations
    WHERE room_id = NEW.room_id AND status = 'active';
    IF v_current >= v_max THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Room has reached maximum occupancy.';
    END IF;
END$$

DROP TRIGGER IF EXISTS after_allocation_insert$$

CREATE TRIGGER after_allocation_insert
AFTER INSERT ON room_allocations
FOR EACH ROW
BEGIN
    UPDATE rooms
    SET current_occupancy = current_occupancy + 1,
        status = IF(current_occupancy + 1 >= max_occupancy, 'occupied', 'available')
    WHERE room_id = NEW.room_id;
END$$

DROP TRIGGER IF EXISTS after_allocation_vacate$$

CREATE TRIGGER after_allocation_vacate
AFTER UPDATE ON room_allocations
FOR EACH ROW
BEGIN
    IF OLD.status = 'active' AND NEW.status = 'vacated' THEN
        UPDATE rooms
        SET current_occupancy = GREATEST(current_occupancy - 1, 0),
            status = IF(current_occupancy - 1 <= 0, 'available', 'available')
        WHERE room_id = NEW.room_id;
    END IF;
END$$

DROP TRIGGER IF EXISTS before_fee_update$$

CREATE TRIGGER before_fee_update
BEFORE UPDATE ON fees
FOR EACH ROW
BEGIN
    IF NEW.status = 'overdue' AND OLD.status = 'pending' THEN
        SET NEW.late_fee = ROUND(
            OLD.amount * 0.02 * CEIL(DATEDIFF(CURRENT_DATE, OLD.due_date) / 7),
            2
        );
    END IF;
END$$

DELIMITER ;
