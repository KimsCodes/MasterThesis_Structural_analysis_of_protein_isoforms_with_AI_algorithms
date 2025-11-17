
# -*- coding: utf-8 -*-
"""
Created on Tue Sep  9 10:02:00 2025

@author: kimle
"""
import warnings
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from cartopy import crs as ccrs, feature as cfeature

# DATA
# --------------------------------------------------------
pyl12_P67L = pd.read_csv('tables/eco_data_pyl12_P67L.csv')
pyl12_Q100R = pd.read_csv('tables/eco_data_pyl12_Q100R.csv')
pyl12_N98T = pd.read_csv('tables/eco_data_pyl12_N98T.csv')
pyl13_V102L = pd.read_csv('tables/eco_data_pyl13_V102L.csv')


#print(pyl12_P67L)


#  Suppress warnings issued by Cartopy when downloading data files
warnings.filterwarnings('ignore')

# MAP SIZE EUROPE
projPC = ccrs.PlateCarree()

# EUROPE
lonW = -10
lonE = 30
latS = 35
latN = 75
#SOUTHERN SWEDEN
#lonW = 10
#lonE = 17
#latS = 53
#latN = 60

cLon = (lonE + lonW) / 2
cLat = (latN + latS) / 2
res= '50m'

# LAT & LONG
# --------------------------------------------------------
current_table = pyl12_N98T
lats = current_table['lat']
lons = current_table['long']

# PLOT SIZE
fig = plt.figure(figsize=(22, 17))
ax = plt.subplot(1, 1, 1, projection=projPC)


# GRID
gl = ax.gridlines(
    draw_labels=True, linewidth=1, color='gray', alpha=0.5, linestyle='--')

gl.xlabel_style = {"size": 30, "color": "black"}
gl.ylabel_style = {"size": 30, "color": "black"}

# POSITION
ax.set_extent([lonW, lonE, latS, latN], crs=projPC)

# FEATURES
ax.set_facecolor(cfeature.COLORS['water'])
ax.add_feature(cfeature.LAND)
ax.add_feature(cfeature.LAKES, alpha=0.5)
ax.add_feature(cfeature.STATES)
ax.add_feature(cfeature.RIVERS)
ax.coastlines(resolution=res, linewidth=0.5, color='black')
ax.add_feature(cfeature.BORDERS, linewidth=0.5, edgecolor='black')

# DATA POINTS
ax.scatter(lons, 
           lats, 
           color='red', 
           edgecolors='red', 
           s=80, # data point size / 80 for europe map, 200 for sweden map
           alpha=1, # transparency
           marker='o', 
           transform=ccrs.PlateCarree())




# LABLE DATA POINTS
# =============================================================================
# for lon, lat, label in zip(lons, lats, labels):
#     ax.text(lon+0.3, lat+0.3, label, fontsize=10, weight="bold", transform=ccrs.PlateCarree())
# =============================================================================


