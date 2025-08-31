from PySide6.QtGui import QPixmap, QIcon
from PySide6.QtCore import QSize
from artworks.utils.paths import resource_path

class PatchedQPixmap(QPixmap):
    def __init__(self, path=None):
        if path and isinstance(path, str):
            fixed_path = resource_path(path)
        else:
            fixed_path = path
        super().__init__(fixed_path)


class PatchedIcon(QIcon):
    def __init__(self,relative_path: str = None, size=QSize(16, 16), mode=QIcon.Mode.Normal, state=QIcon.State.Off):
        super().__init__()
        if relative_path:
            path = resource_path(relative_path)
            self.addFile(path, size, mode, state)

    def addFile(self, relative_path: str, size=QSize(), mode=QIcon.Mode.Normal, state=QIcon.State.Off):
        fixed_path = resource_path(relative_path)
        super().addFile(fixed_path, size, mode, state)

