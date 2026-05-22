ton_kho = 100 

while True :
  quantity = int(input('Nhập số lượng muốn xuất: '))
  
  if quantity < 0 :
    print('Không được nhập số âm , vui lòng nhập lại !!')
    continue
  
  if quantity > ton_kho :
    print('Kho không đủ hàng  vui lòng nhập lại  !!')
    continue
  
  ton_kho -= quantity
  print("XUẤT KHO THÀNH CÔNG")
  print(f'Tồn kho còn lại : {ton_kho}')
  
  break