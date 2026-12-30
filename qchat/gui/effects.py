import math
import secrets
import time
from datetime import datetime, timedelta
from typing import Tuple

import numpy as np
from qgis.PyQt.QtCore import QCoreApplication, QEventLoop, Qt, QTimer
from qgis.PyQt.QtGui import QIcon, QTransform
from qgis.PyQt.QtWidgets import QHBoxLayout, QLabel, QMessageBox, QWidget
from qgis.utils import iface

from qchat.__about__ import DIR_PLUGIN_ROOT
from qchat.gui.dlg_geotrigpt import GeotriGPTDialog


def dizzy(
    duration: int = 3,
    d: int = 12,
    r: int = 6,
    interval: int = 50,
    should_start: bool = True,
) -> QTimer:
    """Dizz command, make QGIS shake.

    :param duration: duration in seconds
    :param d: max offset in pixels
    :param r: max rotation in degrees
    :param interval: refresh interval in milliseconds
    :param should_start: whether to start the timer immediately
    :return: QTimer instance
    """

    canvas = iface.mapCanvas()
    stop_time = datetime.now() + timedelta(seconds=duration)

    initial_scene_rect = canvas.sceneRect()
    initial_transform = canvas.transform()

    timer = QTimer()
    timer.setInterval(interval)

    def dizz():
        if datetime.now() >= stop_time:
            timer.stop()
            canvas.setSceneRect(initial_scene_rect)
            canvas.setTransform(initial_transform)
            canvas.refresh()
            return

        rect = initial_scene_rect.translated(
            secrets.randbelow(2 * d + 1) - d, secrets.randbelow(2 * d + 1) - d
        )
        canvas.setSceneRect(rect)

        matrix = QTransform()
        matrix.rotate(secrets.randbelow(2 * r + 1) - r)
        canvas.setTransform(matrix)

        canvas.refresh()

    timer.timeout.connect(dizz)

    if should_start:
        timer.start()

    return timer


def coords8(size: int, nb_points: int = 100) -> Tuple[int, int]:
    t = np.linspace(0, 2 * np.pi, nb_points)
    x = size * np.sin(t)
    y = size * np.cos(t) / 2
    return (x, y)


def flick_of_the_wrist(
    duration: int = 3,
    size: int = 500,
    nb_points: int = 20,
    interval: int = 50,
    should_start: bool = True,
) -> QTimer:
    canvas = iface.mapCanvas()
    stop_time = datetime.now() + timedelta(seconds=duration)

    center = canvas.center()
    cx, cy = center.x(), center.y()
    coords = coords8(size, nb_points)

    i = 0
    up = True

    timer = QTimer()
    timer.setInterval(interval)

    def flick():
        nonlocal cx, cy, i, up

        if datetime.now() >= stop_time:
            timer.stop()
            return

        nx, ny = coords[0][i], coords[1][i]
        dx, dy = nx - cx, ny - cy

        rect = canvas.sceneRect()
        rect.moveTo(dx, dy)
        canvas.setSceneRect(rect)

        cx = nx
        cy = ny

        if up:
            i += 1
            if i >= nb_points - 1:
                up = False
        else:
            i -= 1
            if i <= 0:
                up = True

    timer.timeout.connect(flick)

    if should_start:
        timer.start()

    return timer


def vortex(
    duration: int = 2,
    zfactor: int = 30,
    interval: int = 50,
    should_start: bool = True,
) -> QTimer:
    """Vortex command, makes QGIS canvas zoom in and out like it's in a vortex.

    :param duration: duration in seconds
    :param zfactor: maximum zoom factor (e.g. 15 means zooming in up to 15x and out to 1/15x)
    :param interval: refresh interval in milliseconds
    :param should_start: whether to start the timer immediately
    :return: QTimer instance
    """
    canvas = iface.mapCanvas()
    initial_scale = canvas.scale()
    stop_time = datetime.now() + timedelta(seconds=duration)

    timer = QTimer()
    timer.setInterval(interval)

    total_steps = (duration * 1000) // interval
    step = 0

    def zoom_effect():
        nonlocal step

        if datetime.now() >= stop_time:
            canvas.zoomScale(initial_scale)
            timer.stop()
            return

        t = step / total_steps
        factor = math.sin(t * math.pi)
        zoom_factor = 1 + (factor * zfactor)
        canvas.zoomScale(initial_scale / zoom_factor)

        step += 1

    timer.timeout.connect(zoom_effect)

    if should_start:
        timer.start()

    return timer


def looping(
    duration: int = 2,
    interval: int = 50,
    should_start: bool = True,
) -> QTimer:
    """Looping command, makes QGIS turn around like it's on a loop.

    :param duration: duration in seconds
    :param interval: refresh interval in milliseconds
    :param should_start: whether to start the timer immediately
    :return: QTimer instance
    """
    canvas = iface.mapCanvas()
    initial_rotation = canvas.rotation()
    stop_time = datetime.now() + timedelta(seconds=duration)

    timer = QTimer()
    timer.setInterval(interval)

    total_steps = (duration * 1000) // interval
    step = 0

    def rotate_effect():
        nonlocal step

        if datetime.now() >= stop_time:
            canvas.setRotation(initial_rotation)
            timer.stop()
            return

        t = step / total_steps
        angle = 360 * math.sin(t * math.pi)
        canvas.setRotation(initial_rotation + angle)

        step += 1

    timer.timeout.connect(rotate_effect)

    if should_start:
        timer.start()

    return timer


def wizz(
    duration: int = 3,
    d: int = 12,
    interval: int = 50,
    should_start: bool = True,
) -> QTimer:
    """Wizz command, make the entire QGIS application shake like MSN effect.

    :param duration: duration in seconds
    :param d: max offset in pixels
    :param interval: refresh interval in milliseconds
    :param should_start: whether to start the timer immediately
    :return: QTimer instance
    """

    main_window = iface.mainWindow()
    stop_time = datetime.now() + timedelta(seconds=duration)

    # Check if window is maximized and store the state
    was_maximized = main_window.isMaximized()
    if was_maximized:
        main_window.showNormal()  # Restore window to normal state temporarily

    original_pos = main_window.pos()

    timer = QTimer()
    timer.setInterval(interval)

    def wizz_effect():
        if datetime.now() >= stop_time:
            timer.stop()
            main_window.move(original_pos)
            # Restore maximized state if it was maximized before
            if was_maximized:
                main_window.showMaximized()
            return

        # Calculate random offset
        offset_x = secrets.randbelow(2 * d + 1) - d
        offset_y = secrets.randbelow(2 * d + 1) - d

        # Apply shake effect to main window
        main_window.move(original_pos.x() + offset_x, original_pos.y() + offset_y)

    timer.timeout.connect(wizz_effect)

    if should_start:
        timer.start()

    return timer


def geotrigpt() -> None:
    dialog = GeotriGPTDialog()
    dialog.exec_()


def jeanclaude() -> None:
    QMessageBox.warning(
        None,
        "Token usage limit reached.",
        "⚠️ Token usage limit reached.\n"
        "Please refill or upgrade your account subscription.\n"
        "For more details, visit https://geotribu.fr/about/sponsoring/",
    )


def galette_saucisse() -> None:
    QMessageBox.information(
        None,
        "Time for galette-saucisse?",
        "A strike notice has just been submitted to the relevant authorities.\n\n"
        "The geopackages have just formed a trade union. Will the PostGIS databases join the movement? The shapefiles out there don't seem to be making much of an effort...\n\n"
        "Please save your data.",
    )


def three_crocodiles() -> None:
    """Freezes QGIS for 3 seconds, with one more crocodile each second."""
    main_window = iface.mainWindow()
    overlay = QWidget(main_window)
    overlay.setStyleSheet("background: transparent;")
    overlay.setGeometry(main_window.rect())
    layout = QHBoxLayout(overlay)
    layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
    overlay.show()

    crocodile = QIcon(str(DIR_PLUGIN_ROOT / "resources/images/crocodile.svg"))
    for _ in range(3):
        label = QLabel(overlay)
        label.setPixmap(crocodile.pixmap(256, 128))
        layout.addWidget(label)
        label.show()
        layout.activate()
        overlay.repaint()
        # flush display only: no user input, no incoming QChat message
        QCoreApplication.processEvents(
            QEventLoop.ProcessEventsFlag.ExcludeUserInputEvents
            | QEventLoop.ProcessEventsFlag.ExcludeSocketNotifiers
        )
        time.sleep(1)

    overlay.deleteLater()
