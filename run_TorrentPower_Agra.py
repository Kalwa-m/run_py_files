import os
import sys

sys.path.append("/home/ubuntu/RPAEBBillingApi")
import time

from rpaebbills.ebbillfiles.TorrentPower_Agra import TorrentPowerAgra

TorrentPowerAgra('all', '', '', 1, '', '')
