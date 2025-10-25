import sqlite3

def init_db():
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT UNIQUE NOT NULL,
            group_name TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_contact(name, phone, group_name):
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO contacts (name, phone, group_name) VALUES (?, ?, ?)",
            (name, phone, group_name),
        )
        conn.commit()
        print("✅ Thêm liên hệ thành công!")
    except sqlite3.IntegrityError:
        print("❌ Số điện thoại đã tồn tại!")
    finally:
        conn.close()

def show_contacts():
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contacts")
    rows = cursor.fetchall()
    conn.close()
    if rows:
        print("\n📞 DANH SÁCH LIÊN HỆ:")
        print("-" * 40)
        for r in rows:
            print(f"ID: {r[0]} | Tên: {r[1]} | SĐT: {r[2]} | Nhóm: {r[3]}")
        print("-" * 40)
    else:
        print("⚠️ Chưa có liên hệ nào.")

def search_contact(name):
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contacts WHERE name LIKE ?", ('%' + name + '%',))
    rows = cursor.fetchall()
    conn.close()
    if rows:
        print("\n🔍 KẾT QUẢ TÌM KIẾM:")
        print("-" * 40)
        for r in rows:
            print(f"ID: {r[0]} | Tên: {r[1]} | SĐT: {r[2]} | Nhóm: {r[3]}")
        print("-" * 40)
    else:
        print("❌ Không tìm thấy liên hệ nào!")

def update_contact(contact_id, name=None, phone=None, group_name=None):
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contacts WHERE id=?", (contact_id,))
    data = cursor.fetchone()
    if not data:
        print("❌ Không tìm thấy liên hệ.")
        conn.close()
        return
    new_name = name if name else data[1]
    new_phone = phone if phone else data[2]
    new_group = group_name if group_name else data[3]
    cursor.execute(
        "UPDATE contacts SET name=?, phone=?, group_name=? WHERE id=?",
        (new_name, new_phone, new_group, contact_id),
    )
    conn.commit()
    conn.close()
    print("✅ Cập nhật liên hệ thành công!")

def delete_contact(contact_id):
    conn = sqlite3.connect("contacts.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM contacts WHERE id=?", (contact_id,))
    conn.commit()
    conn.close()
    print("🗑️ Đã xóa liên hệ thành công!")

def menu():
    init_db()
    while True:
        print("""
=================================
      📱 QUẢN LÝ DANH BẠ
=================================
1. Thêm liên hệ mới
2. Hiển thị danh sách liên hệ
3. Tìm kiếm liên hệ theo tên
4. Chỉnh sửa liên hệ
5. Xóa liên hệ
0. Thoát
=================================
        """)
        choice = input("👉 Chọn chức năng: ")
        if choice == "1":
            name = input("Nhập tên: ")
            phone = input("Nhập số điện thoại: ")
            group_name = input("Nhập nhóm (gia đình, bạn bè, công việc,...): ")
            add_contact(name, phone, group_name)
        elif choice == "2":
            show_contacts()
        elif choice == "3":
            name = input("Nhập tên cần tìm: ")
            search_contact(name)
        elif choice == "4":
            try:
                contact_id = int(input("Nhập ID liên hệ cần sửa: "))
                name = input("Tên mới (bỏ trống nếu không đổi): ")
                phone = input("SĐT mới (bỏ trống nếu không đổi): ")
                group_name = input("Nhóm mới (bỏ trống nếu không đổi): ")
                update_contact(contact_id, name or None, phone or None, group_name or None)
            except ValueError:
                print("⚠️ ID phải là số!")
        elif choice == "5":
            try:
                contact_id = int(input("Nhập ID liên hệ cần xóa: "))
                delete_contact(contact_id)
            except ValueError:
                print("⚠️ ID phải là số!")
        elif choice == "0":
            print("👋 Tạm biệt! Hẹn gặp lại!")
            break
        else:
            print("⚠️ Lựa chọn không hợp lệ, vui lòng thử lại!")

if __name__ == "__main__":
    menu()
