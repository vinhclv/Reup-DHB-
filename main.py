import os
import time
import threading
import traceback
import pyperclip
from pywinauto.application import Application
import pywinauto.mouse as mouse
import pywinauto.keyboard as kb

# Đường dẫn trỏ chung vào thư mục Output của Project 1
OUTPUT_DIR = r"\\Synology-new\data share\Dat\TheNews_Raw_cp\Output"

# =========================================================
# LUỒNG 1: DHB UPLOAD WORKER
# =========================================================
def dhb_upload_worker():
    while True:
        try:
            if os.path.exists(OUTPUT_DIR):
                project_folders = [f for f in os.listdir(OUTPUT_DIR) if os.path.isdir(os.path.join(OUTPUT_DIR, f))]
                
                for folder_name in project_folders:
                    folder_path = os.path.join(OUTPUT_DIR, folder_name)
                    
                    marker_post_done = os.path.join(folder_path, "_DA_XU_LY_OUTPUT_XONGG.txt")
                    marker_upload_done = os.path.join(folder_path, "_UPLOADED_YOUTUBE.txt")   
                    
                    # Nếu đã hậu kỳ xong nhưng chưa Upload
                    if os.path.exists(marker_post_done) and not os.path.exists(marker_upload_done):
                        has_video = any(f.endswith("_DUBBED.mp4") or f.endswith(".mp4") for f in os.listdir(folder_path))
                        
                        if has_video:
                            print(f"\n🚀 [DHB UPLOAD] Bắt đầu xử lý dự án: {folder_name}")
                            
                            try:
                                # 1. Kết nối và gọi cửa sổ lên trên cùng 
                                app = Application(backend="uia").connect(title="DHB Reup Youtube v8.174")
                                main_window = app.window(title="DHB Reup Youtube v8.174")
                                main_window.set_focus()
                                time.sleep(1)

                                # ==========================================
                                # BƯỚC 0: CHUYỂN SANG TAB TRÌNH CHỈNH SỬA
                                # ==========================================
                                # print("   👉 Đang chuyển sang Tab Trình chỉnh sửa...")
                                # # Bắt cái Tab dựa trên tên. Thường trong UIA nó có control_type="TabItem"
                                # try:
                                #     tab_chinh_sua = main_window.child_window(title="Trình chỉnh sửa", control_type="TabItem")
                                #     tab_chinh_sua.click_input()
                                # except:
                                #     # Nếu tóm bằng TabItem không được thì tóm bừa tất cả mọi thứ có tên "Trình chỉnh sửa"
                                #     tab_chinh_sua = main_window.child_window(title_re=".*Trình chỉnh sửa.*", found_index=0)
                                #     tab_chinh_sua.click_input()
                                # time.sleep(1) # Chờ giao diện tab chuyển đổi xong

                                # # 2. CHỌN LOẠI -> FOLDER (Đậm chất phím tắt)
                                # print("   👉 Đang chọn Loại: Folder")
                                # cb_type = main_window.child_window(auto_id="cbType", control_type="ComboBox")
                                
                                # # Click 1 nhát vào ô để mở bảng pop-up
                                # cb_type.click_input()
                                # time.sleep(1) # Chờ cái bảng chọn đầu vào nổi lên
                                
                                # # Dùng keyboard của pywinauto để gửi phím thẳng vào cái bảng đang nổi lên
                                # import pywinauto.keyboard as kb
                                # kb.send_keys("{TAB 4}")
                                # time.sleep(0.5)
                                # kb.send_keys("{ENTER}")
                                
                                # time.sleep(1)

                                # # 3. Nhập đường dẫn File (Copy 100% logic từ đoạn Import File TTS của bạn)
                                # print(f"   👉 Đang nạp thư mục: {folder_path}")
                                # txt_input = main_window.child_window(auto_id="txtInput", control_type="Edit")
                                # txt_input.click_input()
                                # txt_input.type_keys("^a{BACKSPACE}")
                                # time.sleep(0.5)
                                # # Paste đường dẫn giống bạn làm
                                # pyperclip.copy(folder_path)
                                # txt_input.type_keys("^v")
                                # time.sleep(1)

                                # # 4. Bấm nút Thêm
                                # print("   👉 Đang bấm nút Thêm...")
                                # btn_add = main_window.child_window(title="Thêm", control_type="Button")
                                # btn_add.click_input()

                                # # 5. Xử lý popup Bộ Lọc (Kịch bản tốc độ cao: TAB 2 lần -> ENTER)
                                # print("   👉 Xử lý nhanh bảng Bộ lọc bằng phím...")
                                # time.sleep(0.5) # Chỉ cần nghỉ nửa giây cho popup nảy lên hẳn
                                
                                # # Tab 2 lần để trỏ đúng vị trí theo quy luật bạn mò ra
                                # kb.send_keys("{TAB 2}")
                                # time.sleep(0.2)
                                
                                # # Bấm Enter chốt sổ
                                # kb.send_keys("{ENTER}")
                                
                                # time.sleep(3) 
                                # print("   ✅ Đã nạp xong video vào bảng!")

                                # # 6. MỞ BẢNG RẢI ĐỀU TIÊU ĐỀ & CHỌN EXCEL
                                # print("   👉 Đang mở chức năng Rải đều tiêu đề...")
                                # btn_rai_tieu_de = main_window.child_window(title_re=".*Rải đều tiêu đề.*", control_type="Button")
                                
                                # rect_rai = btn_rai_tieu_de.rectangle()
                                # # Click bằng tọa độ thật
                                # mouse.click(button='left', coords=(rect_rai.mid_point().x, rect_rai.mid_point().y))
                                
                                # time.sleep(2) 
                                
                                # popup_tieu_de = main_window.child_window(title="Đặt tiêu đề", control_type="Window")
                                # popup_tieu_de.set_focus()

                                # time.sleep(1)
                                
                                # print("   👉 Đang định vị nút Chọn từ Excel...")
                                # btn_excel = popup_tieu_de.child_window(auto_id="SimpleButton3")
                                # rect_ex = btn_excel.rectangle()
                                # mouse.click(button='left', coords=(rect_ex.mid_point().x, rect_ex.mid_point().y))
                                # time.sleep(2)

                                # # ==========================================
                                # # 7. CHỌN OPTION & NẠP FILE EXCEL (COMBO BÀN PHÍM)
                                # # ==========================================
                                # print("   👉 Đang chạy combo phím để chọn Option và nạp Excel...")
                                
                                # # Chạy đúng chuỗi phím bạn đã mò ra: Space, Tab Space, Tab Space, Tab Space
                                # kb.send_keys("{SPACE}{TAB}{SPACE}{TAB}{SPACE}{TAB}{SPACE}")
                                # time.sleep(0.5)
                                
                                # excel_file_path = os.path.join(folder_path, f"{folder_name}.xlsx")
                                
                                # # Copy và Dán đường dẫn
                                # pyperclip.copy(excel_file_path)
                                # kb.send_keys("^v")
                                # time.sleep(1)
                                
                                # # Enter chốt sổ bảng chọn file
                                # kb.send_keys("{ENTER}")
                                # time.sleep(2)
                                # print(f"   ✅ Đã nạp thành công file: {folder_name}.xlsx")

                                # # ==========================================
                                # # 8. BẤM OK ĐỂ CHỐT BẢNG "ĐẶT TIÊU ĐỀ"
                                # # ==========================================
                                # print("   👉 Đang bấm OK chốt bảng Đặt tiêu đề...")
                                # popup_tieu_de.set_focus()
                                # time.sleep(0.5)
                                
                                # # Lại dùng chiêu Tọa độ Headshot để bấm nút OK cho chắc cốp
                                # btn_ok_tieu_de = popup_tieu_de.child_window(title="OK", control_type="Button")
                                # rect_ok = btn_ok_tieu_de.rectangle()
                                # mouse.click(button='left', coords=(rect_ok.mid_point().x, rect_ok.mid_point().y))
                                
                                # time.sleep(2)
                                # print("   🎉 XONG PHẦN CẤU HÌNH TIÊU ĐỀ TỪ EXCEL!")
                                




                                # ==========================================
                                # 9. GẮN THUMBNAIL (BẮN TỌA ĐỘ THEO GỐC POPUP)
                                # ==========================================
                                print("   👉 Bắt đầu vòng lặp gắn Thumbnail cho toàn bộ dự án...")

                                video_files = [f for f in os.listdir(folder_path) if f.endswith("_DUBBED.mp4") or f.endswith(".mp4")]
                                tong_so_video = len(video_files)
                                print(f"   👉 Phát hiện {tong_so_video} video cần gắn Thumb.")

                                image_files = [f for f in os.listdir(folder_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
                                if not image_files:
                                    print("   ⚠️ Không tìm thấy ảnh Thumbnail. Bỏ qua bước gắn Thumb!")
                                else:
                                    thumb_path = os.path.join(folder_path, image_files[0]) 
                                    
                                    # Lấy gốc tọa độ tương đối của phần mềm (Main Window)
                                    rect_app = main_window.rectangle()
                                    OFFSET_X = 1169  # (Giữ nguyên tọa độ ngang của bạn)
                                    OFFSET_Y = 413   # (Tâm điểm tuyệt đối của Y dòng 1)
                                    CHIEU_CAO_DONG = 25 # (Chiều cao chính xác của 1 ô)
                                    
                                    
                                    for i in range(tong_so_video):
                                        print(f"\n   👉 Đang xử lý Thumbnail cho video số {i+1}...")
                                        
                                        # 1. Bắn chuột mở bảng Sửa
                                        CLICK_X = rect_app.left + OFFSET_X
                                        CLICK_Y = rect_app.top + OFFSET_Y + (i * CHIEU_CAO_DONG)
                                        mouse.click(button='left', coords=(CLICK_X, CLICK_Y))
                                        
                                        print("   👉 Đang chờ bảng Chi tiết video xuất hiện...")
                                        time.sleep(3) # Chờ cứng 3 giây cho bảng nảy lên hoàn toàn
                                        
                                        try:
                                            # Bắt chính xác cái cửa sổ đang nằm TRÊN CÙNG của app (chính là bảng Sửa)
                                            # Cách này miễn nhiễm với việc DevExpress giấu tên cửa sổ!
                                            popup_sua = app.top_window()
                                            rect_popup = popup_sua.rectangle()
                                            
                                            # Tọa độ bạn vừa đo (chuẩn theo góc trên bên trái của Popup)
                                            POPUP_OFFSET_X = 189
                                            POPUP_OFFSET_Y = 549
                                            
                                            # Tính tọa độ click thực tế trên màn hình
                                            HINH_NHO_X = rect_popup.left + POPUP_OFFSET_X
                                            HINH_NHO_Y = rect_popup.top + POPUP_OFFSET_Y
                                            
                                            # Ép Focus thẳng mặt vào ô Hình nhỏ
                                            print(f"   👉 Đang click ép Focus vào ô Hình nhỏ (Tọa độ: {HINH_NHO_X}, {HINH_NHO_Y})...")
                                            mouse.click(button='left', coords=(HINH_NHO_X, HINH_NHO_Y))
                                            time.sleep(0.5)
                                            
                                            # 3. Nạp link ảnh (Ctrl+A để xóa trắng phòng hờ, rồi Ctrl+V)
                                            print("   👉 Đang nạp link ảnh...")
                                            pyperclip.copy(thumb_path)
                                            kb.send_keys("^a^v")
                                            time.sleep(0.5)
                                            
                                            # 4. Chốt Lưu bằng Combo phím của bạn
                                            print("   👉 Đang chốt Lưu bảng...")
                                            kb.send_keys("{TAB}")
                                            time.sleep(0.3)
                                            kb.send_keys("{SPACE}")
                                            
                                        except Exception as e:
                                            print(f"   ⚠️ Lỗi khi xử lý Popup: {e}")
                                            # Phòng hờ: Gõ ESC để thoát bảng nếu lỗi, tránh kẹt code
                                            kb.send_keys("{ESC}")

                                        time.sleep(2.5) # Chờ bảng đóng hẳn rồi mới lặp sang video tiếp theo
                                        print(f"   ✅ Đã xử lý xong video {i+1}!")

                                return
                            except Exception as auto_err:
                                print(f"❌ Lỗi Auto Click DHB:")
                                traceback.print_exc()
                                return
                        else:
                            print(f"⚠️ [DHB UPLOAD] Bỏ qua {folder_name}: Có cờ hoàn thành nhưng KHÔNG TÌM THẤY VIDEO MP4!")
                            
        except Exception as e:
            print(f"⚠️ Lỗi ở luồng DHB: {e}")
        
        time.sleep(5) 

if __name__ == "__main__":
    t_dhb = threading.Thread(target=dhb_upload_worker, daemon=True)
    t_dhb.start()

    print("==================================================")
    print("🌐 HỆ THỐNG AUTO UPLOAD (PROJECT 2) ĐÃ KHỞI ĐỘNG")
    print("⚠️ CẢNH BÁO: Không thao tác chuột/phím khi tool đang nạp dự án!")
    print("==================================================")
    
    while True:
        try:
            time.sleep(1)
        except KeyboardInterrupt:
            print("\n🛑 Đã dừng hệ thống Upload.")
            break