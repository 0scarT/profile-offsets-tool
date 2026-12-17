# Profile Offsets Tool – User Guide

Profile Offsets Tool draws elevation (or slope) profiles along a line from **raster layers**, **mesh layers** or **point vector layers with an elevation field**. The resulting graph can be exported as an image, as a 3D/2D DXF polyline, or copied as a table.

---

## 1. Installation

**Requirements:** QGIS 3.40 – 4.x. No other plugins or Python packages are needed (NumPy ships with QGIS; PyQtGraph and dxfwrite are bundled with the plugin).
*Optional:* Matplotlib, which adds a second plotting library.

1. Copy the plugin folder into your QGIS profile's plugin directory:
   - Windows: `%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins\profile_offsets_tool`
   - Linux: `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/profile_offsets_tool`
   - macOS: `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins/profile_offsets_tool`
2. Restart QGIS, then open **Plugins → Manage and Install Plugins…** and enable **Profile Offsets Tool**.

## 2. Starting the tool

Click the **Profile Offsets Tool** icon in the toolbar, or go to **Plugins → Profile Offsets Tool → Terrain profile (offsets)**.
A dock panel opens and the map cursor changes to the profile tool. To close the tool, close the dock panel.

The panel has a graph area at the top and three tabs at the bottom: **Profile**, **Table** and **Settings**.

## 3. Quick start

1. Load a DEM (or another raster) into QGIS.
2. Start Profile Offsets Tool. The currently active layer is added automatically if it can be profiled.
3. With **Selection** set to *Temporary polyline*, **left-click** on the map to add vertices.
4. **Right-click** to finish the line. The profile appears in the graph.
5. **Right-click** again to clear the line and start over.

## 4. Choosing the line to profile

On the **Profile** tab, the **Selection** drop-down sets where the line comes from:

| Mode | How to use it |
|---|---|
| **Temporary polyline** | Left-click to add vertices, right-click to finish. Right-click again to clear. With *Live update* enabled, the graph updates after every click. |
| **Selected polyline** | Make a line (or point) vector layer active, then click a feature on the map. The closest feature is selected and profiled. |
| **Selected layer** | All features of the active line/point layer are profiled as one continuous line. The profile updates when you change the active layer. |

## 5. Managing profiled layers

Use the buttons on the **Profile** tab:

- **Add Layer** opens a list of profilable layers in the map.
  - *Raster:* choose the band.
  - *Point vector layer:* choose the numeric field holding the elevation (`z` is pre-selected if it exists).
  - *Mesh layer:* choose the dataset.
- **Remove Layer** removes a layer from the graph.

The layer table also has these controls:

- Click the **checkbox** to show or hide a layer's curve.
- Click the **color cell** to change the curve color.

You can add the same raster several times with different bands. Each one becomes its own curve.

## 6. Working with the graph

- **Profile type** (drop-down above the graph): *Height*, *Slope (%)* or *Slope (°)*.
- **Interpolated profile:**
  - Checked: values are sampled along the whole line.
  - Unchecked: only the line's vertices are sampled.
- **minimum / maximum** spin boxes set the Y-axis range.
- **Reset view** fits the graph to the data.
- **PyQtGraph navigation:**
  - Drag to pan.
  - Use the mouse wheel to zoom.
  - Right-click the graph for more view options.
- **Show cursor:** a cursor follows the mouse on the graph.
- **Link mouse position** (the checkbox next to *Show cursor*): moving the mouse over the graph shows the matching position on the map.

### Picking points into a layer
With **Show cursor** and **Link mouse position** enabled, and *Save selected points in layer "profile_points"* checked in **Settings**, clicking on the graph saves that point. It goes to a point layer named `profile_points` with these fields:
- `d`: distance from the start of the line
- `z`: value at that point

If the layer doesn't exist, it is created as a temporary memory layer.

## 7. Exporting

Choose a format in the **Save as** drop-down at the bottom of the Profile tab, then click **Save as**:

| Format | PyQtGraph | Matplotlib |
|---|:---:|:---:|
| Graph – PNG | ✅ | ✅ |
| Graph – SVG | ✅ | ✅ |
| Graph – PDF | – | ✅ |
| Graph – print (PS) | – | ✅ |
| 3D line – DXF (x, y, z polyline) | ✅ | ✅ |
| 2D Profile – DXF (distance, z) | ✅ | ✅ |

## 8. Table tab

The **Table** tab has one box per profiled layer, with these buttons:

- **Copy to clipboard** copies distance and value, ready to paste into Excel or LibreOffice.
- **Copy to clipboard (with coordinates)** also copies the X/Y coordinates.
- **Create Temporary layer** creates a memory point layer with the profile points.

## 9. Settings tab

| Setting | Description |
|---|---|
| **Plot library** | *PyQtGraph* (default) or *Matplotlib* (only shown if Matplotlib is installed). |
| **Live update** | Redraw the profile after each click while drawing a temporary polyline. Turn it off for large rasters to keep QGIS responsive. |
| **Fixed axis scale ratio** / **X : Y ratio** | On by default. Lock the X:Y scale. The value is how long one X (distance) unit is drawn compared with one Y (height) unit. The default 0.1 draws heights 10× larger than distances (10× vertical exaggeration); 1 is true scale. PyQtGraph only. |
| **Full resolution enabled** | Unchecked: each segment is sampled with at most 1000 points. Checked: segments are sampled at the raster's full resolution. This is slower. |
| **Save selected points in layer "profile_points"** | See section 6. |
| **Show offset profiles** | Draws two additional profiles parallel to the line, one to the left and one to the right. On by default. "Left" and "right" are as seen walking along the line from its first point to its last point. |
| **Offset distance (m)** | Perpendicular distance from the line to each offset profile, in map units (metres in a metric CRS). The same distance is used on both sides. The default is 5. |
| **Left / Right offset color** | Curve colors of the two offset profiles. |

## 10. Tips & troubleshooting

- **"No raster to add"** means no layer in the map can be profiled, or all of them are already in the table.
- **Units:** distances are in the map CRS units. Use a projected CRS in meters so distances, slopes and offsets make sense.
- **Point layers** need at least one numeric field holding the elevation.
- **Slow profiles:** turn off *Full resolution* and/or *Live update*.
- **Matplotlib** is missing from *Plot library* when it isn't installed in QGIS's Python. PyQtGraph has all the features.
