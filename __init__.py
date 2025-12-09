#-----------------------------------------------------------
# Copyright (C) 2025 Ben Wirf
#-----------------------------------------------------------
# Licensed under the terms of GNU GPL 2
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 2 of the License, or
# (at your option) any later version.
#---------------------------------------------------------------------

from qgis.PyQt.QtCore import Qt

from qgis.PyQt.QtWidgets import (QMainWindow, QAction, QStyle)


def classFactory(iface):
    return WindowActionPlugin(iface)


class WindowActionPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.canvas = self.iface.mapCanvas()
        self.main_action = None

    def initGui(self):
        self.main_action = QAction('Go', self.iface.mainWindow())
        self.main_action.triggered.connect(self.run)
        self.iface.addToolBarIcon(self.main_action)
        self.gui = TestWindow(self.iface)
        
    def run(self):
        self.gui.show()

    def unload(self):
        self.iface.removeToolBarIcon(self.main_action)
        del self.main_action

#####################MAIN WINDOW###################################

class TestWindow(QMainWindow):
    def __init__(self, iface):
        self.iface = iface
        super(TestWindow, self).__init__()
        self.tool_bar = self.addToolBar('My toolbar')
        self.action1 = QAction('Action 1', self.tool_bar)
        self.tool_bar.addAction(self.action1)
        self.action1.triggered.connect(self.action1_triggered)
        
    def action1_triggered(self):
        #print('Action was triggered')
        if self.height() == 400:
            self.setFixedHeight(500)
        else:
            self.setFixedHeight(400)
        
    def keyPressEvent(self, e):
        #print(e.key())
        if e.key() == 83 and e.modifiers() and Qt.ControlModifier:
            self.action1.trigger()
            
    def showEvent(self, e):
        self.setMinimumWidth(850)
        self.setMinimumHeight(400)
        self.setGeometry(QStyle.alignedRect(
            Qt.LeftToRight,
            Qt.AlignCenter,
            self.size(),
            self.iface.mainWindow().geometry()))
        