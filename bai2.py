#  1: Dữ liệu có thể bị tiêm nhiễm các giá trị phi lý như điểm âm hoặc sai kiểu dữ liệu 
#  Dẫn đến các hàm tính toán bị sai , lỗi TypeError
#  2: Decorator dùng để kiểm tra dữ liệu trước khi gán vào __points
#  3: việc ử dụng self bắt buỗ phải tạo đối tượng trước mới gọi được hàm,gây lãng phí bộ nhớ,
#  sai leehjc logic vì ta cần kiểm tra hóa đơn cho khách trước
# 4:  để hàm hoạt động như một tiện ích ta cần dùng decorater @staticmethod
#  Sự khác biệt :
#  @staticmethod: không nhận tham số(self, cls), hoạt động như hàm cục bộ bình thường nhưng được gom nhóm trong 1 class để tường minh chức năng
#  @classmethod : bắt buộc phải có tham số cls đại diện cho chính lớp đó, dùng để thao tác với các thuộc tính , phương thức trong class
# 

class MenberCard :
    def __init__(self,customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points= points
        
    @property
    def points(self):
        return self.__points
    
    @points.setter
    def points(self, value):
        if isinstance(value,int) and value>=0:
            self.__points += value
        else:
            print("Dữ liệu điểm không hợp lệ")
            
    def add_points(self, amount):
        if isinstance(amount,int) and amount>=0:
                self.__points += amount
        else:
            print("Số điểm cộng thêm không hợp lệ")
            
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount>=200000
    
#  khởi tạo thẻ mới
card1 = MenberCard('Lê Văn C', 100)

# trường hợp gõ nhâm gán điểm âm
card1.points = -50
print(f"Điểm của {card1.customer_name} sau khi gán lỗi: {card1.points}\n")

#  kiêm tra hóa đơn trên 250k
bill = 250000
result = MenberCard.is_eligible_for_voucher(bill)
print(f"Hóa đơn {bill:,} VNĐ có được tặng Voucher không? -> {result}")   