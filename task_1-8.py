import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return self.__name_items
    
    @property
    def number_items(self):
        return self.__number_items
    
    def add_item_to_cheque(self, name):
        try:
            if len(name) == 0 or len(name) > 40:
                raise ValueError
            elif name not in self.__item_price:
                raise NameError
            else:
                self.__name_items.append(name)
                self.__number_items += 1
                print(self.__name_items)
                print(self.__number_items)
        
        except ValueError:
            print('Нельзя добавить товар, если в его названии нет символов или их больше 40')

        except NameError:
            print('Позиция отсутствует в товарном справочнике')

    def delete_item_from_check(self, name):
        try:
            self.__name_items.remove(name)
            self.__number_items -= 1
            print(self.__name_items)
            print(self.__number_items)
            
        except ValueError:
            raise NameError('Позиция отсутствует в чеке')

    def check_amount(self):
        total = []
        for item in self.__name_items:
            total.append(self.__item_price[item])
        
        if len(total) > 10:
            return sum(total) * 0.9
        else:
            return sum(total)
        
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        with_tax = 0
        for item in self.__name_items:
            if self.__tax_rate[item] == 20:
                twenty_percent_tax.append(item)
                total.append(self.__item_price[item])
        
        for i in total:
            with_tax += i * 0.2
        
        if len(total) > 10:
            return with_tax * 0.9
        else:
            return with_tax

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        with_tax_sum = 0
        for item in self.__name_items:
            if self.__tax_rate[item] == 10:
                ten_percent_tax.append(item)
                total.append(self.__item_price[item])
        
        for i in total:
            with_tax_sum += i * 0.1
        
        if len(total) > 10:
            return with_tax_sum * 0.9
        else:
            return with_tax_sum

    def total_tax(self):
        total_tax_sum = 0
        for i in self.__name_items:
            item_price = self.__item_price[i]
            iten_tax = self.__tax_rate[i]
            if iten_tax == 10:
                total_tax_sum += item_price * 0.1
                return total_tax_sum
            else:
                total_tax_sum += item_price * 0.2
                return total_tax_sum
        
        if self.__name_items > 10:
            return total_tax_sum * 0.9
        else:
            return total_tax_sum

    @staticmethod
    def get_telephone_number(telephone_number):
        try:
            if len(str(telephone_number)) > 10:
                raise ValueError('Необходимо ввести 10 цифр после "+7"')
            if not float(telephone_number):
                raise ValueError('Необходимо ввести цифры')
            return f'+7{telephone_number}'
                
        except ValueError as e:
            print(e)


cheque = OnlineSalesRegisterCollector()
cheque.add_item_to_cheque('kitty')
cheque.add_item_to_cheque('')
cheque.add_item_to_cheque('kiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiity')
cheque.add_item_to_cheque('kiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiity')

cheque.add_item_to_cheque('чипсы')
cheque.add_item_to_cheque('печенье')
cheque.add_item_to_cheque('молоко')
cheque.add_item_to_cheque('кефир')
cheque.add_item_to_cheque('кола')

cheque.delete_item_from_check('кола')

print(cheque.check_amount())

print(cheque.twenty_percent_tax_calculation())
print(cheque.ten_percent_tax_calculation())

print(cheque.total_tax())

print(cheque.get_telephone_number(55555555555))
print(cheque.get_telephone_number(123232322.3))
print(cheque.get_telephone_number(1234567890))