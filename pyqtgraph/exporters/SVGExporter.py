"""SVG exporter for the Profile Offsets Tool's bundled pyqtgraph.

Upstream pyqtgraph builds the SVG by hand with xml.dom.minidom, parsing and
rewriting Qt's SVG output. This replacement renders the scene through Qt's
own QSvgGenerator instead (like ImageExporter does with a QImage), so no XML
is parsed at all.
"""

from .. import functions as fn
from ..parametertree import Parameter
from ..Qt import QtCore, QtGui, QtSvg, QtWidgets
from .Exporter import Exporter

translate = QtCore.QCoreApplication.translate
__all__ = ['SVGExporter']


class SVGExporter(Exporter):
    Name = "Scalable Vector Graphics (SVG)"
    allowCopy = True

    def __init__(self, item):
        Exporter.__init__(self, item)
        tr = self.getTargetRect()

        scene = item.scene() if isinstance(item, QtWidgets.QGraphicsItem) else item
        bgbrush = scene.views()[0].backgroundBrush()
        bg = bgbrush.color()
        if bgbrush.style() == QtCore.Qt.BrushStyle.NoBrush:
            bg.setAlpha(0)

        self.params = Parameter.create(name='params', type='group', children=[
            {'name': 'background', 'title': translate("Exporter", 'background'), 'type': 'color', 'value': bg},
            {'name': 'width', 'title': translate("Exporter", 'width'), 'type': 'float', 'value': tr.width(),
             'limits': (0, None)},
            {'name': 'height', 'title': translate("Exporter", 'height'), 'type': 'float', 'value': tr.height(),
             'limits': (0, None)},
            {'name': 'antialias', 'title': translate("Exporter", 'antialias'), 'type': 'bool', 'value': True},
        ])
        self.params.param('width').sigValueChanged.connect(self.widthChanged)
        self.params.param('height').sigValueChanged.connect(self.heightChanged)

    def widthChanged(self):
        sr = self.getSourceRect()
        ar = sr.height() / sr.width()
        self.params.param('height').setValue(self.params['width'] * ar, blockSignal=self.heightChanged)

    def heightChanged(self):
        sr = self.getSourceRect()
        ar = sr.width() / sr.height()
        self.params.param('width').setValue(self.params['height'] * ar, blockSignal=self.widthChanged)

    def parameters(self):
        return self.params

    def export(self, fileName=None, toBytes=False, copy=False):
        if toBytes is False and copy is False and fileName is None:
            self.fileSaveDialog(filter="Scalable Vector Graphics (*.svg)")
            return

        w = int(round(self.params['width']))
        h = int(round(self.params['height']))
        if w <= 0 or h <= 0:
            raise ValueError("Cannot export SVG with size=0 (requested %dx%d)" % (w, h))

        targetRect = QtCore.QRectF(0, 0, w, h)
        sourceRect = QtCore.QRectF(self.getSourceRect())
        origTargetRect = self.getTargetRect()
        resolutionScale = w / origTargetRect.width() if origTargetRect.width() else 1.0

        buffer = None
        generator = QtSvg.QSvgGenerator()
        if fileName is not None and not (toBytes or copy):
            generator.setFileName(str(fileName))
        else:
            buffer = QtCore.QBuffer()
            buffer.open(QtCore.QIODevice.OpenModeFlag.WriteOnly)
            generator.setOutputDevice(buffer)
        generator.setSize(QtCore.QSize(w, h))
        generator.setViewBox(targetRect)
        generator.setTitle("pyqtgraph SVG export")

        painter = QtGui.QPainter(generator)
        try:
            self.setExportMode(True, {
                'antialias': self.params['antialias'],
                'background': self.params['background'],
                'painter': painter,
                'resolutionScale': resolutionScale})
            painter.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing, self.params['antialias'])
            background = fn.mkColor(self.params['background'])
            if background.alpha() > 0:
                painter.fillRect(targetRect, background)
            self.getScene().render(painter, targetRect, sourceRect)
        finally:
            self.setExportMode(False)
            painter.end()

        if buffer is None:
            return None
        data = bytes(buffer.data())
        buffer.close()
        if toBytes:
            return data
        md = QtCore.QMimeData()
        md.setData('image/svg+xml', QtCore.QByteArray(data))
        QtWidgets.QApplication.clipboard().setMimeData(md)
        return None


SVGExporter.register()
