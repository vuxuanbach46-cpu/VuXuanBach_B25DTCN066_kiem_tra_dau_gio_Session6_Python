inventory_quantity = int(input('Nhâp số lượng tồn kho: '))

if inventory_quantity >= 50 : 
  print('Trình trạng: Hàng đầy kho')
elif inventory_quantity >= 10 :
  print('TRình trạng : mức an toàn')
else :
  print('Tình trạng sắp hết hàng , cần báo cáo nhập thêm')