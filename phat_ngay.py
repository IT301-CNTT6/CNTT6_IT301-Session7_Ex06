def play_now(playlist, code):
    # Danh sách rỗng
    if playlist.head is None:
        return False

    # Bài hát đã ở đầu danh sách
    if playlist.head.value == code:
        return True

    prev = playlist.head

    while prev.next is not None:
        if prev.next.value == code:
            node = prev.next

            # Gỡ node khỏi danh sách
            prev.next = node.next

            # Cập nhật tail nếu gỡ bài cuối
            if node is playlist.tail:
                playlist.tail = prev

            # Giảm số lượng bài sau khi gỡ
            playlist.size -= 1

            # Thêm bài vừa gỡ vào đầu
            playlist.add_first(code)

            return True

        prev = prev.next

    # Không tìm thấy bài hát
    return False