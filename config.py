import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'personnel-management-secret-key')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        # 'mysql+pymysql://root:123456@localhost:3306/personnel_management?charset=utf8mb4'
        'mysql+pymysql://root:123456@192.168.239.129:3306/personnel_management?charset=utf8mb4'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    RSA_PRIVATE_KEY_PATH = os.path.join(BASE_DIR, 'keys', 'privateKey.pem')
    RSA_PUBLIC_KEY_PATH = os.path.join(BASE_DIR, 'keys', 'publicKey.pem')
