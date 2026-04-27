DELIMITER $$

DROP PROCEDURE IF EXISTS sp_allocate_room$$

CREATE PROCEDURE sp_allocate_room(
    IN  p_user_id      INT,
    IN  p_gender       VARCHAR(10),
    IN  p_room_type    VARCHAR(10),
    IN  p_allocated_by INT,
    OUT p_status       INT,
    OUT p_room_id      INT,
    OUT p_message      VARCHAR(255)
)
sp_allocate_room: BEGIN
    DECLARE v_existing INT DEFAULT 0;
    DECLARE v_room_id  INT DEFAULT NULL;

    SELECT COUNT(*) INTO v_existing
    FROM room_allocations
    WHERE user_id = p_user_id AND status = 'active';

    IF v_existing > 0 THEN
        SET p_status  = 1;
        SET p_room_id = NULL;
        SET p_message = 'Student already has an active room allocation.';
        LEAVE sp_allocate_room;
    END IF;

    SELECT r.room_id INTO v_room_id
    FROM rooms r
    WHERE (r.gender_type = p_gender OR r.gender_type = 'mixed')
      AND r.room_type = p_room_type
      AND r.status = 'available'
      AND r.current_occupancy < r.max_occupancy
    ORDER BY r.room_id
    LIMIT 1;

    IF v_room_id IS NULL THEN
        IF EXISTS (
            SELECT 1 FROM rooms
            WHERE (gender_type = p_gender OR gender_type = 'mixed')
              AND room_type = p_room_type
        ) THEN
            SET p_status  = 3;
            SET p_room_id = NULL;
            SET p_message = 'All matching rooms are at full capacity.';
        ELSE
            SET p_status  = 2;
            SET p_room_id = NULL;
            SET p_message = 'No rooms found matching the specified gender and type.';
        END IF;
        LEAVE sp_allocate_room;
    END IF;

    INSERT INTO room_allocations (user_id, room_id, allocated_by)
    VALUES (p_user_id, v_room_id, p_allocated_by);

    IF ROW_COUNT() = 0 THEN
        SET p_status  = 4;
        SET p_room_id = NULL;
        SET p_message = 'Database error during room allocation.';
        LEAVE sp_allocate_room;
    END IF;

    SET p_status  = 0;
    SET p_room_id = v_room_id;
    SET p_message = 'Room allocated successfully.';
END$$

DROP PROCEDURE IF EXISTS sp_process_fee_payment$$

CREATE PROCEDURE sp_process_fee_payment(
    IN  p_fee_id    INT,
    IN  p_paid_date DATE,
    OUT p_status    INT,
    OUT p_late_fee  DECIMAL(8,2),
    OUT p_message   VARCHAR(255)
)
sp_process_fee_payment: BEGIN
    DECLARE v_amount   DECIMAL(8,2);
    DECLARE v_due_date DATE;
    DECLARE v_status   VARCHAR(20);
    DECLARE v_weeks    INT;
    DECLARE v_late     DECIMAL(8,2) DEFAULT 0.00;

    SELECT amount, due_date, status
    INTO v_amount, v_due_date, v_status
    FROM fees
    WHERE fee_id = p_fee_id;

    IF v_amount IS NULL THEN
        SET p_status   = 1;
        SET p_late_fee = 0;
        SET p_message  = 'Fee record not found.';
        LEAVE sp_process_fee_payment;
    END IF;

    IF v_status = 'paid' THEN
        SET p_status   = 2;
        SET p_late_fee = 0;
        SET p_message  = 'Fee has already been paid.';
        LEAVE sp_process_fee_payment;
    END IF;

    IF p_paid_date IS NULL THEN
        SET p_status   = 3;
        SET p_late_fee = 0;
        SET p_message  = 'Invalid payment date.';
        LEAVE sp_process_fee_payment;
    END IF;

    IF p_paid_date > v_due_date THEN
        SET v_weeks = CEIL(DATEDIFF(p_paid_date, v_due_date) / 7);
        SET v_late  = ROUND(v_amount * 0.02 * v_weeks, 2);
    END IF;

    UPDATE fees
    SET status    = 'paid',
        paid_date = p_paid_date,
        late_fee  = v_late
    WHERE fee_id = p_fee_id;

    SET p_status   = 0;
    SET p_late_fee = v_late;
    SET p_message  = 'Payment processed successfully.';
END$$

DELIMITER ;
