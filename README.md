# Profile Offsets Tool

QGIS plugin that plots profile lines from raster layers or point vector layers with an elevation field,
with optional **offset profiles** to the left and right of the drawn line (configurable distance and colour)
and a configurable **X:Y axis scale ratio**.
Supports multiple lines as well as graph export to svg, pdf, png or csv file.
Supports 3D polyline export to dxf.

It has its own name, menu, dock and settings, so it can be installed side by side with the original Profile Tool.

**Author:** Oscar Törsleff

![Profile Offsets Tool icon](icons/profileIcon.png)

## Installation

Requires QGIS 3.40 – 4.x. Nothing else to install: PyQtGraph and dxfwrite are bundled
(Matplotlib is optional and adds a second plotting library).

- **From QGIS:** *Plugins → Manage and Install Plugins…*, search for **Profile Offsets Tool** and click *Install*.
- **From a zip:** *Plugins → Manage and Install Plugins… → Install from ZIP*.

## Usage

1. Load a DEM (or another raster, a mesh layer, or a point layer with an elevation field).
2. Click the **Profile Offsets Tool** toolbar icon, or *Plugins → Profile Offsets Tool → Terrain profile (offsets)*.
   A dock panel opens; the active layer is added automatically if it can be profiled.
3. **Left-click** on the map to add vertices, **right-click** to finish the line. The profile appears in the graph.
   Right-click again to clear the line and start over.
4. The centre profile is drawn together with a **left** and a **right offset profile**
   (left/right as seen walking from the first to the last point of the line).

Instead of drawing a temporary line you can profile a selected feature or a whole line layer
(*Selection* drop-down on the *Profile* tab).

Settings (on the **Settings** tab):

| Setting | Default |
|---|---|
| Show offset profiles | On |
| Offset distance | 5 m (map units), same on both sides |
| Left / right offset colour | light blue / orange |
| Fixed X:Y axis scale ratio | 0.1 (10× vertical exaggeration); 1 = true scale |

Results can be exported as PNG, SVG, PDF, a 3D or 2D DXF polyline, copied as a table, or saved as a point layer.

See the **[full user guide](USAGE.md)** for all options, exports and troubleshooting.

## Building a release

Bump `version` (and add a `changelog` entry) in `metadata.txt`, commit, then run

    python scripts/build_zip.py

and upload `dist/profile_offsets_tool-<version>.zip` at https://plugins.qgis.org.
Only files tracked by git are packaged.

## Origin

This is a fork of the [Profile Tool](https://github.com/PANOimagen/profiletool) QGIS plugin
(version 4.3.4), by Borys Jurgiel, Patrice Verchere, Etienne Tourigny and Javier Becerra
(maintained by PANOimagen S.L., itself a fork of etiennesky/profiletool).

**License:**

    This program is free software: you can redistribute it and/or modify
    it under the terms of the GNU General Public License as published by
    the Free Software Foundation, either version 2 of the License, or
    (at your option) any later version.

    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.

    You should have received a copy of the GNU General Public License
    along with this program.  If not, see <https://www.gnu.org/licenses/>.
