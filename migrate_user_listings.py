from app import create_app
from app.db import get_db

app = create_app()
with app.app_context():
    db = get_db()
    sql = (
        "CREATE TABLE IF NOT EXISTS user_listings ("
        "id            INT PRIMARY KEY AUTO_INCREMENT,"
        "user_id       INT NOT NULL,"
        "user_name     VARCHAR(255) NOT NULL,"
        "user_email    VARCHAR(255) NOT NULL,"
        "title         VARCHAR(255) NOT NULL,"
        "location      VARCHAR(255) NOT NULL,"
        "price         VARCHAR(100) NOT NULL,"
        "land_size     VARCHAR(100) NOT NULL,"
        "bedrooms      INT NOT NULL DEFAULT 1,"
        "has_pool      TINYINT(1) NOT NULL DEFAULT 0,"
        "has_garden    TINYINT(1) NOT NULL DEFAULT 0,"
        "has_balcony   TINYINT(1) NOT NULL DEFAULT 0,"
        "image_url     VARCHAR(255) NOT NULL DEFAULT 'images/villa1.jpg',"
        "status        VARCHAR(50)  NOT NULL DEFAULT 'pending',"
        "admin_note    TEXT,"
        "property_id   INT,"
        "created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,"
        "updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"
        ")"
    )
    db.execute(sql)
    db.commit()
    print("user_listings table created/verified successfully!")
