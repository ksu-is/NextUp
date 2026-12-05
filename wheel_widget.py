
import random

from PyQt5.QtCore import (
    Qt, QTimer, QElapsedTimer,
    QRectF, QPointF, pyqtSignal
)

from PyQt5.QtGui import (
    QPainter, QColor, QPen, QPolygonF
)

from PyQt5.QtWidgets import QWidget


class GameWheel(QWidget):

    finished = pyqtSignal(object)

    def __init__(self):
        super().__init__()

        self.games = []
        self.rotation = 0
        self.winner = None

        self.setFixedHeight(320)

        self.colors = [
            "#7771dc",
            "#4d467e",
            "#4f8c95",
            "#916cba",
            "#5263a0",
            "#825678"
        ]

        # Create the animation timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)

        self.clock = QElapsedTimer()

    # Update the games shown on the wheel
    def set_games(self, games):
        self.timer.stop()
        self.games = games.copy()
        self.rotation = 0
        self.update()

    # Start spinning the wheel
    def spin(self):
        if not self.games or self.timer.isActive():
            return

        winner_index = random.randrange(len(self.games))
        self.winner = self.games[winner_index]

        segment = 360 / len(self.games)

        target = -(winner_index + 0.5) * segment

        self.start_rotation = self.rotation

        self.end_rotation = (
            self.rotation + 1440
            + (target - self.rotation) % 360
        )

        self.clock.start()
        self.timer.start(16)

    # Animate the wheel and gradually slow it down
    def animate(self):
        progress = min(self.clock.elapsed() / 2800, 1)

        eased = 1 - (1 - progress) ** 3

        self.rotation = (
            self.start_rotation
            + (self.end_rotation - self.start_rotation)
            * eased
        )

        self.update()

        if progress >= 1:
            self.timer.stop()
            self.finished.emit(self.winner)

    # Draw the wheel
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        cx = self.width() / 2
        cy = self.height() / 2

        radius = min(self.width(), self.height()) / 2 - 22

        if radius <= 0:
            return

        wheel_rect = QRectF(
            cx - radius,
            cy - radius,
            radius * 2,
            radius * 2
        )

        # Display an empty wheel if no games match
        if not self.games:
            painter.setBrush(QColor("#37354f"))
            painter.setPen(Qt.NoPen)
            painter.drawEllipse(wheel_rect)

            painter.setPen(QColor("#f0f1f5"))
            painter.drawText(
                wheel_rect,
                Qt.AlignCenter,
                "No matching games"
            )
            return

        count = len(self.games)
        segment = 360 / count

        # Draw every game segment
        for index, game in enumerate(self.games):

            start = (
                90 + self.rotation % 360
                + index * segment
            )

            color = self.colors[index % len(self.colors)]

            painter.setBrush(QColor(color))
            painter.setPen(QPen(QColor("#20232d"), 2))

            painter.drawPie(
                wheel_rect,
                round(start * 16),
                round(segment * 16)
            )

            # Draw the game title inside its segment
            angle = (start + segment / 2) % 360

            painter.save()
            painter.translate(cx, cy)
            painter.rotate(-angle)

            painter.setPen(QColor("#ffffff"))

            font = painter.font()
            font.setPointSize(9)
            font.setBold(True)
            painter.setFont(font)

            if 90 < angle < 270:
                painter.rotate(180)

                text_rect = QRectF(
                    -radius * 0.90,
                    -10,
                    radius * 0.65,
                    20
                )
            else:
                text_rect = QRectF(
                    radius * 0.25,
                    -10,
                    radius * 0.65,
                    20
                )

            text = game["title"]

            # Use numbers for larger libraries
            if count > 12:
                text = str(index + 1)

            text = painter.fontMetrics().elidedText(
                text,
                Qt.ElideRight,
                int(text_rect.width())
            )

            painter.drawText(
                text_rect,
                Qt.AlignCenter,
                text
            )

            painter.restore()

        # Draw the center of the wheel
        painter.setBrush(QColor("#20232d"))
        painter.setPen(QPen(QColor("#a6a2ff"), 2))

        painter.drawEllipse(
            QPointF(cx, cy), 18, 18
        )

        # Draw the stationary pointer
        pointer = QPolygonF([
            QPointF(cx - 13, cy - radius - 8),
            QPointF(cx + 13, cy - radius - 8),
            QPointF(cx, cy - radius + 15)
        ])

        painter.setBrush(QColor("#ffffff"))
        painter.setPen(Qt.NoPen)
        painter.drawPolygon(pointer)