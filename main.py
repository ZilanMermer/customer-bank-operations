# Customer adlı bir sınıf oluşturuyoruz (müşteriyi temsil edecek)
class Customer:

    # __init__ metodu sınıf oluşturulduğunda otomatik çalışır
    def __init__(self, name, money):
        self.__name = name      # müşterinin ismini private olarak saklıyoruz (dışarıdan değiştirilemez)
        self.__money = money    # müşterinin parasını private olarak saklıyoruz

    @property  # name değişkenine erişmek için property kullanıyoruz
    def name(self):
        print("returning name")  # isim çağrıldığında mesaj yazdırıyoruz
        return self.__name       # müşterinin ismini geri döndürüyoruz

    @property  # money değişkenini okumak için property
    def money(self):
        print("returning money")  # para bilgisi çağrıldığında mesaj yazdırıyoruz
        return self.__money       # müşterinin parasını geri döndürüyoruz

    @money.setter  # para değerini değiştirmek için setter kullanıyoruz
    def money(self, value):
        self.__money = value     # yeni para miktarını kaydediyoruz


# BankOperations adlı bir sınıf oluşturuyoruz (banka işlemlerini yapacak)
class BankOperations:

    # para yatırma fonksiyonu
    def deposit(self, customer, amount):
        if amount <= 0:  # eğer yatırılacak para 0 veya daha küçükse hata verir
            raise ValueError("Yatırılan para 0'dan büyük olmalıdır.")
        # müşterinin parasına yatırılan miktarı ekliyoruz
        customer.money = customer.money + amount
        print("Para yatırıldı.")  # işlem mesajı

    # para çekme fonksiyonu
    def withdraw(self, customer, amount):
        if amount > customer.money:  # çekilmek istenen para hesapta olandan fazlaysa
            raise ValueError("Hesapta yeterli para yok.")  # hata ver
        elif amount <= 0:  # çekilecek para 0 veya negatif olamaz
            raise ValueError("Çekilecek para 0'dan büyük olmalıdır.")
        else:
            customer.money = customer.money - amount  # parayı hesaptan düş
            print("Para çekildi.")  # işlem mesajı


# Customer sınıfından bir müşteri oluşturuyoruz
customer1 = Customer("Ardamir", 1000)  # isim: Ardamir, başlangıç parası: 1000

# BankOperations sınıfından bir banka nesnesi oluşturuyoruz
bank = BankOperations()

# müşterinin hesabına 500 para yatırıyoruz
bank.deposit(customer1, 500)

# müşterinin hesabından 300 para çekiyoruz
bank.withdraw(customer1, 300)

# müşterinin ismini ekrana yazdırıyoruz
print(customer1.name)

# müşterinin kalan parasını ekrana yazdırıyoruz
print(customer1.money)
