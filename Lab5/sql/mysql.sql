SET NAMES utf8mb4;

CREATE TABLE student_record (
    id INTEGER PRIMARY KEY,
    full_name VARCHAR(100),
    group_code VARCHAR(30)
) DEFAULT CHARACTER SET utf8mb4;

INSERT INTO student_record VALUES
(1, 'Новіков Іван', '6.1214-пі-2');