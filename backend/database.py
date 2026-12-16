import os
import mysql.connector
from config import Config

CA_PATH = os.path.join(os.path.dirname(__file__), "isrgrootx1.pem")

def get_connection():
    return mysql.connector.connect(
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME,
        ssl_ca=CA_PATH,
        ssl_verify_cert=True,
        ssl_verify_identity=True,
        use_pure=True
    )

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(120) NOT NULL,
            email VARCHAR(190) NOT NULL UNIQUE,
            password_hash VARCHAR(255) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id CHAR(36) PRIMARY KEY,
            user_id INT NOT NULL,
            student_name VARCHAR(120) NOT NULL,
            roll_number VARCHAR(50) NOT NULL,
            mathematics DECIMAL(5,2) NOT NULL,
            science DECIMAL(5,2) NOT NULL,
            english DECIMAL(5,2) NOT NULL,
            social_studies DECIMAL(5,2) NOT NULL,
            computer_science DECIMAL(5,2) NOT NULL,
            total DECIMAL(6,2) NOT NULL,
            percentage DECIMAL(5,2) NOT NULL,
            grade VARCHAR(2) NOT NULL,
            passed BOOLEAN NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            CONSTRAINT fk_results_user
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    conn.commit()
    cur.close()
    conn.close()
