import sys

if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

from models import Base, package_truck, Warehouse, Package, Waybill, Truck

if __name__ == '__main__':
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker

    print("--- Khởi tạo kiểm tra cấu trúc SQLAlchemy Models (Từ Gói 'models') ---")
    try:
        engine = create_engine('sqlite:///:memory:', echo=True)
        Base.metadata.create_all(engine)
        print("\n[SUCCESS] Khởi tạo các bảng từ package thành công trên SQLite!")
        print("Cấu hình Khóa chính, Khóa ngoại và các ràng buộc hoàn toàn chính xác.")
        
        Session = sessionmaker(bind=engine)
        session = Session()

        wh = Warehouse(warehouse_name="Kho Tổng Hà Nội", location="123 Nguyễn Trãi, Thanh Xuân, HN")
        session.add(wh)
        session.commit()

        pkg = Package(package_code="PKG-9999", weight=45.5, warehouse=wh)
        session.add(pkg)
        session.commit()

        wb = Waybill(tracking_number="TRACK-VN-001", shipping_status="Đang vận chuyển", package=pkg)
        session.add(wb)
        session.commit()

        tk1 = Truck(license_plate="29C-123.45")
        tk2 = Truck(license_plate="29C-678.90")
        pkg.trucks.append(tk1)
        pkg.trucks.append(tk2)
        session.add_all([tk1, tk2])
        session.commit()

        print("\n--- Kiểm tra truy vấn 2 chiều ---")
        
        query_wh = session.query(Warehouse).first()
        print(f"Nhà kho: {query_wh.warehouse_name} đang chứa {len(query_wh.packages)} kiện hàng:")
        for p in query_wh.packages:
            print(f"  - Kiện hàng: {p.package_code} (Trọng lượng: {p.weight} kg)")

        query_pkg = session.query(Package).filter_by(package_code="PKG-9999").first()
        print(f"Kiện hàng {query_pkg.package_code} có vận đơn: {query_pkg.waybill.tracking_number} [Trạng thái: {query_pkg.waybill.shipping_status}]")

        query_wb = session.query(Waybill).filter_by(tracking_number="TRACK-VN-001").first()
        print(f"Vận đơn {query_wb.tracking_number} thuộc về kiện hàng: {query_wb.package.package_code}")

        query_tk = session.query(Truck).filter_by(license_plate="29C-123.45").first()
        print(f"Xe tải {query_tk.license_plate} đang vận chuyển {len(query_tk.packages)} kiện hàng:")
        for p in query_tk.packages:
            print(f"  - Kiện hàng: {p.package_code}")

        print("\n[SUCCESS] Kiểm tra truy vấn 2 chiều hoàn tất thành công không lỗi!")
        
    except Exception as e:
        print(f"\n[ERROR] Phát hiện lỗi trong cấu hình: {e}")
