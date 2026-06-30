from abc import ABC, abstractmethod


class BaseLesson(ABC):
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code, lesson_title):
        self.lesson_code = lesson_code
        self.lesson_title = lesson_title.strip().upper()
        self.__duration_minutes = 0

    # Property chỉ cho phép đọc thời lượng
    @property
    def duration_minutes(self):
        return self.__duration_minutes

    # Hàm nội bộ dùng để cập nhật thời lượng
    def add_duration(self, minutes):
        if minutes <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )
        self.__duration_minutes += minutes

    # Bắt buộc lớp con phải cài đặt
    @abstractmethod
    def calculate_completion_score(self):
        pass

    # Bắt buộc lớp con phải cài đặt
    @abstractmethod
    def update_content(self, new_data):
        pass

    # Nạp chồng toán tử cộng
    def __add__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes + other.duration_minutes

    # Nạp chồng toán tử so sánh
    def __lt__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes < other.duration_minutes

    # Kiểm tra mã bài học
    @staticmethod
    def validate_lesson_code(lesson_code):
        return lesson_code.startswith("LMS") and len(lesson_code) == 10

    # Thay đổi điểm cơ bản toàn hệ thống
    @classmethod
    def update_base_points(cls, new_points):
        cls.base_completion_points = new_points


class VideoLesson(BaseLesson):
    def __init__(self, lesson_code, lesson_title):
        super().__init__(lesson_code, lesson_title)
        self.video_quality = "1080p"
        self.view_count = 0

    def play_video(self):
        self.view_count += 1

    def update_content(self, new_data):
        self.video_quality = new_data

    def calculate_completion_score(self):
        return (
            self.base_completion_points
            + self.duration_minutes * 0.5
        )


class CodingChallenge(BaseLesson):
    def __init__(self, lesson_code, lesson_title):
        super().__init__(lesson_code, lesson_title)
        self.number_of_testcases = 1
        self.difficulty_multiplier = 1.5

    def update_content(self, new_data):
        if new_data <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )
        self.number_of_testcases = new_data

    def calculate_completion_score(self):
        return (
            self.base_completion_points
            * self.number_of_testcases
            * self.difficulty_multiplier
        )


class HybridAssessment(VideoLesson, CodingChallenge):
    def __init__(self, lesson_code, lesson_title):
        super().__init__(lesson_code, lesson_title)
        self.number_of_testcases = 5
        self.difficulty_multiplier = 1.5

    def update_content(self, new_data):
        if new_data <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )
        self.number_of_testcases = new_data

    def calculate_completion_score(self):
        video_score = self.duration_minutes * 0.5
        coding_score = (
            self.number_of_testcases
            * self.difficulty_multiplier
            * 10
        )

        return (
            self.base_completion_points
            + video_score
            + coding_score
        )


class AWSS3StorageService:
    def upload_lesson(self, lesson):
        print(
            "[Hệ thống AWS S3]: Đang khởi tạo luồng băng thông kết nối tới LMS..."
        )
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(
            f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học "
            f"{lesson.lesson_code} lên cụm máy chủ an toàn."
        )


class GoogleCloudStorageService:
    def upload_lesson(self, lesson):
        print(
            "[Hệ thống Google Cloud]: Đang khởi tạo kết nối tới LMS..."
        )
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(
            f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học "
            f"{lesson.lesson_code} lên cụm máy chủ an toàn."
        )


def sync_to_cloud(cloud_service, lesson):
    try:
        cloud_service.upload_lesson(lesson)
    except AttributeError:
        print(
            "Dịch vụ lưu trữ đám mây không hợp lệ hoặc chưa ký kết chứng chỉ API liên thông"
        )


lessons = []
current_lesson = None

while True:
    print("\n===== RIKKEI ACADEMY LMS SIMULATOR PRO =====")
    print("1. Khởi tạo bài học mới")
    print("2. Xem thông tin bài học & Kiểm tra thứ tự kế thừa (MRO)")
    print("3. Cập nhật thời lượng & Nội dung bài học")
    print("4. Xem chi tiết điểm thưởng hoàn thành bài học")
    print("5. Kiểm tra gộp thời lượng & So sánh độ dài bài học")
    print("6. Đồng bộ bài giảng lên Nền tảng Đám mây")
    print("7. Thoát chương trình")

    choice = input("Chọn chức năng (1-7): ")

    if choice == "1":
        print("\n--- CHỌN LOẠI BÀI HỌC KHỞI TẠO ---")
        print("1. Video Lesson")
        print("2. Coding Challenge")
        print("3. Hybrid Assessment")

        lesson_type = input("Chọn loại bài học (1-3): ")

        lesson_code = input("Nhập mã bài học 10 ký tự: ")

        if not BaseLesson.validate_lesson_code(lesson_code):
            print(
                "Mã bài học không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng LMS."
            )
            continue

        lesson_title = input("Nhập tiêu đề bài học: ")

        if lesson_type == "1":
            current_lesson = VideoLesson(
                lesson_code,
                lesson_title
            )
            print("Khởi tạo bài học Video thành công!")

        elif lesson_type == "2":
            current_lesson = CodingChallenge(
                lesson_code,
                lesson_title
            )
            print("Khởi tạo Coding Challenge thành công!")

        elif lesson_type == "3":
            current_lesson = HybridAssessment(
                lesson_code,
                lesson_title
            )
            print("Khởi tạo Hybrid Assessment thành công!")

        else:
            print("Lựa chọn không hợp lệ.")
            continue

        lessons.append(current_lesson)

        print("Tiêu đề bài học:",
              current_lesson.lesson_title)

    elif choice == "2":
        if current_lesson is None:
            print("Chưa có bài học nào.")
            continue

        print("\n--- THÔNG TIN BÀI HỌC HIỆN TẠI ---")
        print("Loại bài học:",
              type(current_lesson).__name__)
        print("Nền tảng:",
              BaseLesson.platform_name)
        print("Mã bài học:",
              current_lesson.lesson_code)
        print("Tiêu đề bài học:",
              current_lesson.lesson_title)
        print("Thời lượng bài học:",
              current_lesson.duration_minutes,
              "phút")

        if isinstance(current_lesson,
                      VideoLesson):
            print("Chất lượng video:",
                  current_lesson.video_quality)

        if isinstance(current_lesson,
                      (CodingChallenge,
                       HybridAssessment)):
            print("Số lượng testcase:",
                  current_lesson.number_of_testcases)

        print("\nMRO:")
        for cls in type(current_lesson).__mro__:
            print(cls.__name__)

    elif choice == "3":
        if current_lesson is None:
            print("Chưa có bài học nào.")
            continue

        print("\n1. Giả lập học viên tăng lượt xem video")
        print("2. Cập nhật thông số bài học")
        print("3. Cập nhật thời lượng")

        action = input("Chọn tác vụ (1-3): ")

        try:
            if action == "1":
                if isinstance(
                        current_lesson,
                        (VideoLesson,
                         HybridAssessment)
                ):
                    current_lesson.play_video()
                    print(
                        "Ghi nhận thành công! Học viên đã xem video bài học."
                    )
                    print(
                        f"Tổng số lượt xem hiện tại: {current_lesson.view_count} lượt."
                    )
                else:
                    print(
                        "Chức năng chỉ dành cho Video Lesson hoặc Hybrid Assessment."
                    )

            elif action == "2":
                if isinstance(
                        current_lesson,
                        (CodingChallenge,
                         HybridAssessment)
                ):
                    testcases = int(
                        input(
                            "Nhập số lượng testcase mới: "
                        )
                    )
                    current_lesson.update_content(
                        testcases
                    )
                    print(
                        "Cập nhật thông số thành công!"
                    )

                else:
                    quality = input(
                        "Nhập chất lượng video mới: "
                    )
                    current_lesson.update_content(
                        quality
                    )
                    print(
                        "Cập nhật video thành công!"
                    )

            elif action == "3":
                minutes = int(
                    input(
                        "Nhập thời lượng cần thêm: "
                    )
                )

                current_lesson.add_duration(
                    minutes
                )

                print(
                    "Cập nhật thời lượng thành công!"
                )

        except Exception as e:
            print(e)

    elif choice == "4":
        if current_lesson is None:
            print("Chưa có bài học nào.")
            continue

        score = current_lesson.calculate_completion_score()

        print("\n--- CHI TIẾT ĐIỂM THƯỞNG HOÀN THÀNH ---")
        print("Bài học:",
              current_lesson.lesson_title)
        print("Điểm kinh nghiệm nhận được:",
              score,
              "XP")

    elif choice == "5":
        if len(lessons) < 2:
            print("Cần ít nhất 2 bài học.")
            continue

        other_lesson = lessons[0]

        if other_lesson == current_lesson:
            other_lesson = lessons[1]

        if current_lesson < other_lesson:
            print(
                "Thời lượng bài học hiện tại NGẮN HƠN bài học còn lại."
            )
        else:
            print(
                "Thời lượng bài học hiện tại KHÔNG NGẮN HƠN bài học còn lại."
            )

        print(
            f"Tổng thời lượng của hai bài học là: "
            f"{current_lesson + other_lesson} phút"
        )

    elif choice == "6":
        if current_lesson is None:
            print("Chưa có bài học nào.")
            continue

        print("\n1. AWS S3 Storage")
        print("2. Google Cloud Storage")

        cloud_choice = input(
            "Chọn dịch vụ lưu trữ (1-2): "
        )

        if cloud_choice == "1":
            cloud_service = AWSS3StorageService()
        else:
            cloud_service = GoogleCloudStorageService()

        sync_to_cloud(
            cloud_service,
            current_lesson
        )

    elif choice == "7":
        print(
            "Cảm ơn bạn đã trải nghiệm hệ thống Quản lý Bài học Rikkei Academy LMS Pro!"
        )
        break

    else:
        print("Lựa chọn không hợp lệ.")