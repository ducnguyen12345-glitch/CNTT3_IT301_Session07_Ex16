# Phân tích và thiết kế: phát hiện danh sách phát bị lặp vòng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trạng thái danh sách gốc sau khi gọi | Trong các bẫy |
|---|---|---|---|---|
| `has_loop_v1(head)` | `head`: Node hoặc `None` | `True` nếu có vòng lặp, `False` nếu không | Không thay đổi `value` hoặc `next` | Trả về `True` khi cuối trỏ về đầu, giữa hoặc chính nó; `False` khi rỗng, một node kết thúc ở `None` hoặc mã bài bị trùng nhưng node khác nhau |
| `has_loop_v2(head)` | `head`: Node hoặc `None` | `True` nếu có vòng lặp, `False` nếu không | Không thay đổi `value` hoặc `next` | Kết quả giống `has_loop_v1` trong mọi trường hợp |
| `count_message(head)` | `head`: Node hoặc `None` | Chuỗi thông báo đếm số bài | Không thay đổi danh sách gốc | Rỗng: thông báo danh sách trống; có vòng: thông báo không thể đếm; không vòng: đếm đúng số node |

## 2. Giải pháp 1: Dùng set ghi nhớ node

**Ý tưởng:**
Duyệt danh sách từ `head`, dùng một `set` để ghi nhớ những node đã đi qua. Trước khi đi tiếp, kiểm tra node hiện tại đã xuất hiện trong `set` chưa; nếu có thì danh sách bị lặp vòng, nếu chưa thì thêm node vào `set`.

**Hình minh họa:**

Danh sách bình thường:

```text
ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> None

set:
{ZM001}
{ZM001, ZM002}
{ZM001, ZM002, ZM003}
{ZM001, ZM002, ZM003, ZM004}
{ZM001, ZM002, ZM003, ZM004, ZM005}
Gặp None => Không có vòng lặp.
```

Danh sách bị lặp vòng về ZM003:

```text
ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005
                  ^                       |
                  +-----------------------+

Đã ghi nhớ: ZM001, ZM002, ZM003, ZM004, ZM005

Đi tiếp gặp lại chính node ZM003
=> Node đã có trong set
=> Có vòng lặp.
```

**Mã giả:**

```text
Hàm has_loop_v1(head):
    visited = set rỗng
    current = head

    Trong khi current khác None:
        Nếu current đã có trong visited:
            Trả về True

        Thêm current vào visited
        current = current.next

    Trả về False
```

**Vì sao giải pháp này luôn dừng:**

Nếu danh sách không có vòng lặp, việc duyệt sẽ gặp `None` và kết thúc. Nếu có vòng lặp, sau khi đi qua các node trong phần đầu và vòng lặp, chắc chắn sẽ gặp lại một node đã được ghi nhớ nên hàm trả về `True`.

## 3. Giải pháp 2: Floyd (rùa và thỏ)

**Ý tưởng:**

Sử dụng hai con trỏ `slow` và `fast`, cùng bắt đầu tại `head`. Mỗi vòng lặp, `slow` đi một node, `fast` đi hai node; nếu `fast` gặp `None` thì không có vòng lặp, còn nếu hai con trỏ gặp nhau thì có vòng lặp.


Danh sách bình thường:

```text
ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> None

slow: đi 1 node mỗi vòng
fast: đi 2 node mỗi vòng

fast gặp None
=> Không có vòng lặp.
```

Danh sách bị lặp vòng về ZM003:


ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005
                  ^                       |
                  +-----------------------+

slow: 1 bước
fast: 2 bước

Khi danh sách có vòng, fast sẽ đuổi kịp slow.
Hai con trỏ cùng trỏ tới một node
=> Có vòng lặp.


**Mã giả:**
Hàm has_loop_v2(head):
    slow = head
    fast = head

    Trong khi fast khác None và fast.next khác None:
        slow = slow.next
        fast = fast.next.next

        Nếu slow bằng fast:
            Trả về True

    Trả về False


**Vì sao giải pháp này luôn dừng:**

Nếu không có vòng lặp, `fast` tiến nhanh hơn và cuối cùng gặp `None`, khiến điều kiện vòng lặp sai. Nếu có vòng lặp, hai con trỏ di chuyển trong một số lượng node hữu hạn của vòng; do `fast` tiến nhanh hơn `slow` một node mỗi vòng, chúng chắc chắn gặp nhau.

## 4. So sánh

| Tiêu chí | Giải pháp 1: Set | Giải pháp 2: Floyd |
|---|---|---|
| Thời gian (Big-O) | O(n) trung bình | O(n) |
| Bộ nhớ dùng thêm (Big-O) | O(n) | O(1) |
| Luôn dừng? | Có, vì gặp node cũ thì trả về `True`, hoặc gặp `None` | Có, vì fast gặp `None` hoặc hai con trỏ gặp nhau |
| Dễ đọc, dễ bảo trì | Dễ hiểu, trực quan | Cần hiểu cách di chuyển hai con trỏ |
| Phù hợp với bối cảnh | Dễ triển khai nhưng tốn bộ nhớ khi danh sách dài | Phù hợp hơn vì tiết kiệm bộ nhớ trên điện thoại |

**Với 10.000 bài, số phần tử phải ghi nhớ của từng giải pháp:**

- Giải pháp 1: Trong trường hợp danh sách không có vòng, `set` phải ghi nhớ 10.000 node.
- Giải pháp 2: Chỉ dùng 2 biến con trỏ `slow` và `fast`, không cần ghi nhớ danh sách node.

**Giải pháp được chọn cho `count_message` và lý do:**

Chọn giải pháp 2 (Floyd) thông qua `has_loop_v2`.

Lý do: cả hai giải pháp đều có thời gian O(n), nhưng Floyd chỉ sử dụng O(1) bộ nhớ phụ, trong khi giải pháp dùng `set` cần O(n). Vì hàm kiểm tra được gọi mỗi lần mở danh sách phát trên điện thoại, tiết kiệm bộ nhớ là ưu tiên quan trọng.

## 5. Chạy tay

### Giải pháp 1, danh sách bình thường

Danh sách:
ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> None


| Bước | current | visited | Kết quả |
|---|---|---|---|
| Ban đầu | ZM001 | `{}` | Tiếp tục |
| 1 | ZM001 | `{ZM001}` | Chưa gặp node cũ |
| 2 | ZM002 | `{ZM001, ZM002}` | Chưa gặp node cũ |
| 3 | ZM003 | `{ZM001, ZM002, ZM003}` | Chưa gặp node cũ |
| 4 | ZM004 | `{ZM001, ZM002, ZM003, ZM004}` | Chưa gặp node cũ |
| 5 | ZM005 | `{ZM001, ZM002, ZM003, ZM004, ZM005}` | Chưa gặp node cũ |
| 6 | None | Không đổi | Trả về False |

### Giải pháp 1, danh sách bị lặp vòng về ZM003

Danh sách:
ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005
                  ^                       |
                  +-----------------------+


| Bước | current | visited | Kết quả |
|---|---|---|---|
| Ban đầu | ZM001 | `{}` | Tiếp tục |
| 1 | ZM001 | `{ZM001}` | Thêm node |
| 2 | ZM002 | `{ZM001, ZM002}` | Thêm node |
| 3 | ZM003 | `{ZM001, ZM002, ZM003}` | Thêm node |
| 4 | ZM004 | `{ZM001, ZM002, ZM003, ZM004}` | Thêm node |
| 5 | ZM005 | `{ZM001, ZM002, ZM003, ZM004, ZM005}` | Thêm node |
| 6 | ZM003 | Không đổi | Đã có trong set, trả về True |

### Giải pháp 2, danh sách bình thường

Danh sách:
ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005 -> None

| Bước | slow | fast | Kết quả |
|---|---|---|---|
| Ban đầu | ZM001 | ZM001 | Tiếp tục |
| 1 | ZM002 | ZM003 | Chưa gặp nhau |
| 2 | ZM003 | ZM005 | Chưa gặp nhau |
| 3 | ZM004 | None | fast.next là None, dừng và trả về False |

### Giải pháp 2, danh sách bị lặp vòng về ZM003

Danh sách:

ZM001 -> ZM002 -> ZM003 -> ZM004 -> ZM005
                  ^                       |
                  +-----------------------+


| Bước | slow | fast | Kết quả |
|---|---|---|---|
| Ban đầu | ZM001 | ZM001 | Tiếp tục |
| 1 | ZM002 | ZM003 | Chưa gặp nhau |
| 2 | ZM003 | ZM005 | Chưa gặp nhau |
| 3 | ZM004 | ZM004 | Hai con trỏ gặp nhau, trả về True |

