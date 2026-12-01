#query1
  
USE smart_study_planner;

CREATE TABLE IF NOT EXISTS tasks (
    id INT PRIMARY KEY AUTO_INCREMENT,
    title VARCHAR(100) NOT NULL,
    subject VARCHAR(50) NOT NULL,
    due_date DATE NOT NULL,
    completed BOOLEAN DEFAULT FALSE
);

SHOW TABLES;

DESCRIBE tasks;

#query2
  
USE smart_study_planner;
SELECT * FROM tasks;
