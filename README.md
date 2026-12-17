# Profile Offsets Tool

QGIS plugin that plots profile lines from raster layers or point vector layers with an elevation field,
with optional **offset profiles** to the left and right of the drawn line (configurable distance and colour)
and a configurable **X:Y axis scale ratio**.
Supports multiple lines as well as graph export to svg, pdf, png or csv file.
Supports 3D polyline export to dxf.

It has its own name, menu, dock and settings, so it can be installed side by side with the original Profile Tool.

**Author:** Oscar Törsleff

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
