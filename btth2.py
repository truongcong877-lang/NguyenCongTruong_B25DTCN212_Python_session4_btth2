total_revenue = 0
target_revenue = 0

for i in range(1, 8):
    revenue = int(input(f'Nhập doanh thu ngày {i + 1}'))
    total_revenue += revenue

    if revenue >= 5000000:
        target_revenue += 1

avg_revenue = total_revenue / 7

print('--- BÁO CÁO DOANN THU RIKKEI STORE ---')
print(f'Tổng doanh thu cả tuần: {total_revenue}')
print(f'Doanh thu trung bình mỗi ngày: {avg_revenue}')
print(f'Số ngày đạt doanh thu mục tiêu (5000000 VND): {target_revenue} ngày')