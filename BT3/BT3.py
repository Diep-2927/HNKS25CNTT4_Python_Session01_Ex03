name = str(input('Họ và tên bệnh nhân: '))

import random
id = f'BN{random.randint(1000, 9999)}'

department = str(input('Khoa/Phòng khám chỉ định: '))

print(f'{name} - Mã BN: {id} - Chuyển tới: {department}')