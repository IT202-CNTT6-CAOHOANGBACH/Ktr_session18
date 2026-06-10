def valuedate(promt:'str',type:'str'):
    while True:
        user_input = input(promt)
        if  not user_input:
            print('Mã hàng hóa không được để trống')
            continue
        if type == 'int':
            try:
                value = int(user_input)
                if value <= 0:
                    print("Dữ liệu không được là số âm! Nhập lại")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ! Nhập lại")
                continue
        return user_input
        

def menu():
    print('='*60)
    print('QUAN LI KHO HANG - GROCERY STORE')
    print('='*60)
    print("""
1. Xem danh sách tồn kho
2. Nhập thêm hàng hóa mới
3. Cập nhập số lượng tồn kho theo ID
4. Thoát chương trình          
""")
    print('='*60)

def show_products(inventory):
    if not inventory:
        print('Kho hàng hiên đang trống')
        return
    print('--- DANH SÁCH TỒN KHO ---')
    print(f"{'ID':<5}|{'Tên hàng hóa':<20}|{'Số lượng tồn kho':<5}")
    for index,value in enumerate(inventory):
        print(f"{(value.get('id')):<5}|{(value.get('name')):<20}|{(value.get('quantity')):<5}")
    
def  add_item(inventory):
    input_id = valuedate('Nhập mã hàng hóa(ID): ','str')
    input_name = input('Nhập tên hàng hóa: ')
    input_quanity = valuedate('nhập số lượng hàng hóa: ','int')
    new_pro ={
        'id': input_id, 'name': input_name, 'quantity': input_quanity
    }
    inventory.append(new_pro)
    print("Thêm hàng hóa vào kho thành công")

def update_item(inventory):
    input_update_id = valuedate('Nhập mã hàng hóa cần sửa: ','str')
    flag= True
    for index,value in enumerate(inventory):
        if input_update_id == inventory[index]['id']:
            print(f'Tìm thấy hàng hóa: {value.get('name')}:{value.get('quantity')}')
            new_quantity = int(input('Nhập số lượng mới: '))
            inventory[index]['quantity'] = new_quantity
            print('Cập nhập số lượng thành công')
            flag = False
    if flag:
        print(f'Không tìm thấy hàng hóa có mã{input_update_id}')
        print("thoát")
        return
    
def main():
    inventory = [
        {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
        {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
    ]
    while True:
        menu()
        choice = input('Mời bạn nhập lựa chọn (1-4): ')
        match choice:
            case '1':
                show_products(inventory)
                print()
            case '2':
                add_item(inventory)
                print()
            case '3':
                update_item(inventory)
                print()
            case '4':
                print('Thoát chương trình')
                print()
                break
            case _:
                print('dữ liệu sai nhập lại')
                print()
    
main()