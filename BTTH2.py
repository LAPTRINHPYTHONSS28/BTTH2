from abc import ABC, abstractmethod

# --- Lớp Trừu Tượng & Các Lớp Con ---
class BaseLesson(ABC):
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code, title):
        if not self.validate_lesson_code(lesson_code):
            raise ValueError("Mã bài học không hợp lệ!")
        self.lesson_code = lesson_code
        self.__title = title.upper().strip()
        self.__duration_minutes = 0

    @property
    def duration_minutes(self):
        return self.__duration_minutes

    @abstractmethod
    def calculate_completion_score(self): pass

    @abstractmethod
    def update_content(self, new_data): pass

    def __add__(self, other):
        if not isinstance(other, BaseLesson): return NotImplemented
        return self.duration_minutes + other.duration_minutes

    def __lt__(self, other):
        if not isinstance(other, BaseLesson): return NotImplemented
        return self.duration_minutes < other.duration_minutes

    @staticmethod
    def validate_lesson_code(code):
        return len(code) == 10 and code.startswith("LMS")

    @classmethod
    def update_base_points(cls, new_points):
        cls.base_completion_points = new_points

class VideoLesson(BaseLesson):
    def __init__(self, lesson_code, title, duration, quality="1080p"):
        super().__init__(lesson_code, title)
        self._BaseLesson__duration_minutes = duration
        self.quality = quality
        self.view_count = 0

    def calculate_completion_score(self):
        return self.base_completion_points + (self.duration_minutes * 0.5)

    def update_content(self, new_data):
        self.quality = new_data

    def play_video(self):
        self.view_count += 1

class CodingChallenge(BaseLesson):
    def __init__(self, lesson_code, title, duration, testcases, multiplier=1.5):
        super().__init__(lesson_code, title)
        self._BaseLesson__duration_minutes = duration
        self.testcases = testcases
        self.difficulty_multiplier = multiplier

    def calculate_completion_score(self):
        return self.base_completion_points * self.testcases * self.difficulty_multiplier

    def update_content(self, testcases):
        if testcases <= 0: raise ValueError("Testcase không hợp lệ!")
        self.testcases = testcases

# --- Hybrid Assessment (Đa kế thừa) ---
class HybridAssessment(VideoLesson, CodingChallenge):
    def __init__(self, lesson_code, title, duration, testcases):
        # Dùng trực tiếp __init__ của các cha để tránh xung đột
        VideoLesson.__init__(self, lesson_code, title, duration)
        CodingChallenge.__init__(self, lesson_code, title, duration, testcases)

    def calculate_completion_score(self):
        # Kết hợp logic từ cả 2
        return VideoLesson.calculate_completion_score(self) + \
               (self.testcases * 10) # Ví dụ cộng thêm điểm từ testcase