total_defective_goods = 0 
while True :
  defective_goods = int(input('Nhập số lượng hàng lỗi (Nhập - 1 để dừng nhập): '))
    
  if defective_goods == -1 :
    print('Chương trình đã thống kê xong')
    break
    
  total_defective_goods += defective_goods
    
print(f'Tổng số hàng lỗi thu hồi trong ngày là: {total_defective_goods}') 
