import sys
from PyQt5 import QtWidgets, QtCore
import pyqtgraph as pg
import argparse

pg.setConfigOptions(antialias=True)


class LivePlotWindow(QtWidgets.QMainWindow):
    def __init__(self, timer_interval=20):
        super().__init__()

        self.setWindowTitle("Live Graphs (CSV Stream)")
        self.setGeometry(100, 100, 1600, 900)

        # Dark theme
        pg.setConfigOption('background', '#121212')
        pg.setConfigOption('foreground', '#E0E0E0')

        # Layout
        self.central_widget = QtWidgets.QWidget()
        self.setCentralWidget(self.central_widget)

        layout = QtWidgets.QGridLayout()
        layout.setSpacing(10)
        self.central_widget.setLayout(layout)

        colors = ['#00D1FF', '#00FF9C', '#FF5C5C', '#FFD166']

        self.plots = []
        self.curves = []

        titles = [
            "y = sin(t)",
            "y = cos(t)",
            "y = sin(t) - cos(t)",
            "y = sin(t) + cos(t)"
        ]

        for i in range(4):
            plot = pg.PlotWidget(
                title=f"<span style='font-size:14pt'>{titles[i]}</span>"
            )

            plot.showGrid(x=True, y=True, alpha=0.3)
            plot.setLabel('left', 'Value')
            plot.setLabel('bottom', 'Time (t)')

            pen = pg.mkPen(color=colors[i], width=2.5)
            curve = plot.plot(pen=pen)

            plot.setClipToView(True)
            plot.setDownsampling(mode='peak')

            self.plots.append(plot)
            self.curves.append(curve)

            layout.addWidget(plot, i // 2, i % 2)

        # Storage for streaming data
        self.time_data = {1: [], 2: [], 3: [], 4: []}
        self.value_data = {1: [], 2: [], 3: [], 4: []}

        # Open CSV file
        self.file = open("graph_data.csv", "r")
        self.file.readline()  # skip header

        # Timer
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.read_data)
        self.timer.start(timer_interval)

    def read_data(self):
        while True:
            line = self.file.readline()

            if not line:
                return  # no new data yet

            line = line.strip()
            if not line:
                continue

            try:
                graphnum, t, value = line.split(",")

                graphnum = int(graphnum)
                t = float(t)
                value = float(value)

                self.time_data[graphnum].append(t)
                self.value_data[graphnum].append(value)

                # Update plot
                self.curves[graphnum - 1].setData(
                    self.time_data[graphnum],
                    self.value_data[graphnum]
                )

            except ValueError:
                continue


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Live Plot CSV Stream")
    parser.add_argument(
        "--interval",
        type=int,
        default=20,
        help="Timer interval in milliseconds (default: 20)"
    )

    args = parser.parse_args()

    app = QtWidgets.QApplication(sys.argv)
    window = LivePlotWindow(timer_interval=args.interval)
    window.show()
    sys.exit(app.exec_())