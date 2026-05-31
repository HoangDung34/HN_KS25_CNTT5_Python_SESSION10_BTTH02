playlist = []

while True:
    try:
        choice = int(input("""
    ======== MENU QUẢN LÝ DANH SÁCH PHÁT ========
    1. Thêm bài hát vào danh sách phát
    2. Xem danh sách phát
    3. Xóa bài hát khỏi danh sách
    4. Sắp xếp và trích xuất danh sách                       
    5. Thoát chương trình
    """))
    except:
        print("Vui lòng nhập đúng định dạng số !!!")
        continue

    match choice:
        case 1:
            while True:
                try:
                    choose = int(input("""
                    --- THÊM BÀI HÁT ---
                    1. Thêm vào cuối danh sách
                    2. Chèn vào vị trí cụ thể
                    3. Quay lại menu chính
                    Nhập lựa chọn: 
                    """))
                except:
                    print("Vui lòng nhập đúng định dạng số !!!")
                    continue

                match choose:
                    case 1:
                        new_song = input("Nhập tên bài hát: ").strip()
                        playlist.append(new_song)
                        print(f"Đã thêm thành công bài hát: {new_song}")
                        print(f"số lượng bài hát hiện tại trong playlist: {len(playlist)}")
                    case 2:
                        new_song = input("Nhập tên bài hát: ").strip()
                        position = int(input("Nhập vị trí thêm bài hát: " ))

                        index = position - 1

                        if 0 <= index <= len(playlist):
                            playlist.insert(index, new_song)
                            print(f"Đã thêm thành công bài hát {new_song} vào vị trí {position}")
                            print(f"Tổng số lượng bài hát: {len(playlist)}")
                        else:
                            print("vị trí không hợp lệ")
                    case 3:
                        print("Quay lại menu chính")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ")
        case 2:
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:                
                print("--- DANH SÁCH PHÁT ---")
                for index, song in enumerate(playlist,start=1):
                    print(f"{index}. {song}")
                print(f"Tổng số bài hát: {len(playlist)}")
        case 3:
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                while True:
                    try:
                        del_choice = int(input(
                            """
                        --- XÓA BÀI HÁT ---
                        1. xóa theo tên bài hát
                        2. Xóa theo số thứ tự
                        3. Thoát
                        Nhập lựa chọn:
                        """
                        ))
                    except:
                        print("Vui lòng nhập đúng định dạng số !!!")
                        continue

                    match del_choice:
                        case 1:
                            search_song = input("Nhập tên bài hát muốn xóa: ").strip()

                            if search_song in playlist:
                                playlist.remove(search_song)
                                print(f"Đã xóa bài hát: {search_song}")
                            else:
                                print("Không tìm thấy bài hát trong danh sách phát")
                        case 2:
                            position = int(input("Nhập vị trí cần xóa: "))

                            index = position - 1

                            if 0 <= index < len(playlist):
                                del_song = playlist.pop(index)
                                print(f"Đã xóa thành công bài hát: {del_song}")
                            else:
                                print("Không tìm thấy bài hát trong danh sách phát")
                        case 3:
                            break
                        case _:
                            print("Lựa chọn không hợp lệ !!!")
        case 4:
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                while True:
                    try:
                        sort_choice = int(input(
                            """
                        --- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---
                        1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
                        2. Hiển thị 3 bài hát đầu tiên
                        3. Thoát
                        Nhập lựa chọn:
                        """
                        ))
                    except:
                        print("Vui lòng nhập đúng định dạng số !!!")
                        continue
                    match sort_choice:
                        case 1:
                            playlist.sort()
                            print("Danh sách sau khi sắp xếp:")

                            for index, song in enumerate(playlist, start=1):
                                print(f"{index}. {song}")
                        case 2:
                            print("\n3 bài hát đầu tiên:")

                            for index, song in enumerate(playlist[:3], start=1):
                                print(f"{index}. {song}")
                        case 3:
                            break
                        case _:
                            print("lựa chọn không hợp lệ")
        case 5:
            print("Thoát chương trình")
            break 
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn đúng chức năng từ 1 đến 5 !!!")
