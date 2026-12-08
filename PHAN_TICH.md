# Phân tích lỗi: tính năng "Phát ngay"

## 1. Vì sao số bài thành 5 sau lần gọi đầu? Thiếu dòng lệnh nào?

Dòng playlist.add_first(code) làm size tăng thêm 1
vì trong add_first có lệnh self.size += 1.

Khi gỡ node bằng prev.next = prev.next.next,
chương trình chưa giảm size.

Cần bổ sung:

```python
playlist.size -= 1
```

Như vậy, khi gỡ một bài rồi thêm lại vào đầu,
số lượng bài vẫn giữ nguyên là 4.

## 2. Lần gọi thứ hai: tail trỏ tới node nào sau khi gỡ? Lệnh cần thêm

Sau khi gỡ ZM004, tail vẫn trỏ tới node ZM004 cũ,
mặc dù node này không còn nằm trong danh sách.

Cần cập nhật tail về node đứng trước là ZM002.

```python
if node is playlist.tail:
    playlist.tail = prev
```

Đặt đoạn lệnh này sau khi gỡ node và trước khi
thêm bài hát vào đầu danh sách.

## 3. Lần gọi thứ ba: vì sao có hai bài ZM004?

Vòng while chỉ kiểm tra prev.next.value nên
không kiểm tra giá trị của node head.

Khi ZM004 đã nằm ở đầu, chương trình không tìm
thấy node cần gỡ nhưng vẫn gọi add_first(code).

Vì vậy, danh sách xuất hiện hai bài ZM004.

Cần kiểm tra head trước khi chạy vòng lặp:

```python
if playlist.head.value == code:
    return True
```

## 4. Lần gọi với ZM999: vì sao bài vẫn được thêm và hàm trả True?

ZM999 không tồn tại nên vòng lặp duyệt đến cuối
danh sách và kết thúc khi prev.next là None.

Tuy nhiên, hai lệnh playlist.add_first(code)
và return True vẫn được thực hiện sau vòng lặp.

Điều này khiến ZM999 được thêm dù không tồn tại.

Cần đưa thao tác thêm bài và return True vào
trong trường hợp tìm thấy. Nếu duyệt hết mà
không tìm thấy thì trả về False.

## 5. Vì sao ZM005 không xuất hiện?

Do tail vẫn trỏ tới node ZM004 cũ đã bị gỡ
khỏi danh sách.

Khi gọi add_last("ZM005"), chương trình nối
ZM005 vào sau node ZM004 cũ.

Node này không còn liên kết với danh sách
bắt đầu từ head nên khi duyệt từ head sẽ
không nhìn thấy ZM005.

Cần cập nhật tail chính xác khi gỡ node cuối.

## 6. Vì sao danh sách rỗng báo AttributeError?

Khi danh sách rỗng, playlist.head là None.

Lệnh prev = playlist.head làm prev bằng None.

Khi kiểm tra prev.next, chương trình truy cập
thuộc tính next của None nên báo AttributeError.

Cần kiểm tra danh sách rỗng ngay đầu hàm:

```python
if playlist.head is None:
    return False
```

## 7. Các trường hợp play_now phải kiểm tra và giá trị trả về

| Trường hợp | Việc cần làm | Trả về |
|---|---|---|
| Danh sách rỗng | Không thay đổi danh sách | False |
| Bài đã ở đầu | Giữ nguyên danh sách | True |
| Bài ở giữa | Gỡ node, giảm size và thêm lại vào đầu | True |
| Bài ở cuối | Gỡ node, cập nhật tail, giảm size và thêm lại vào đầu | True |
| Không có bài | Không thêm bài, giữ nguyên danh sách | False |

## 8. Big-O thời gian của play_now và lý do

- Trường hợp tốt nhất: O(1), khi danh sách rỗng
  hoặc bài hát đã nằm ở đầu.
- Trường hợp xấu nhất: O(n), khi bài hát nằm
  cuối danh sách hoặc không tồn tại.
- Độ phức tạp thời gian tổng quát: O(n).
- Độ phức tạp bộ nhớ phụ: O(1).

Vòng while tìm kiếm bài hát quyết định độ phức tạp
thời gian vì có thể phải duyệt qua toàn bộ n node.

Các thao tác gỡ node, cập nhật tail, giảm size
và add_first đều có độ phức tạp O(1).