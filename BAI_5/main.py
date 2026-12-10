"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()
    invalid_count = 0

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            k_text = input("Nhập số thông báo mới nhất muốn xem: ")
            try:
                items = latest(feed, k_text)
                for idx, item in enumerate(items, start=1):
                    print(f"{idx}. {item}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "2":
            text = input("Nhập nội dung thông báo: ")
            try:
                push(feed, text)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            i_text = input(f"Nhập thứ tự thông báo (1..{feed.size}): ")
            try:
                print(notice_at(feed, i_text))
            except (ValueError, IndexError) as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            print("\n--- Đo thêm vào đầu (ms) ---")
            for n, ms_list, ms_ll in bench_front(FRONT_SIZES):
                print(f"n={n:<6} | list.insert(0): {ms_list:9.3f} ms | NoticeFeed.add_first: {ms_ll:9.3f} ms")

            print("\n--- Đo truy cập theo vị trí (ms) ---")
            for n, ms_list, ms_ll in bench_index(INDEX_SIZES):
                print(f"n={n:<6} | list[i]:        {ms_list:9.3f} ms | NoticeFeed.get(i):      {ms_ll:9.3f} ms")

        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break

        else:
            invalid_count += 1
            if invalid_count == 1:
                print("Lựa chọn không hợp lệ.")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()