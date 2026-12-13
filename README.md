# Nikon Z5II · 11 份 NEF 对焦点测试集

**按内容复用**　[11 份原片与缩略图 · CC0](LICENSE)　·　[校验与查看器代码 · MIT](LICENSES/MIT.txt)　·　[原创说明与清单编排 · CC BY 4.0](LICENSES/CC-BY-4.0.txt)　·　[引用信息](CITATION.cff)

用同一张照片检查不同软件的对焦点位置。这里提供 11 份完整的公开 NEF、287 条焦点记录对应的离线叠加页，以及一个只用 Python 标准库的校验程序。

[下载完整测试集](https://github.com/cssn12333/NikonZ-AF-Samples/archive/refs/heads/main.zip) · [仅下载离线交互页](https://raw.githubusercontent.com/cssn12333/NikonZ-AF-Samples/main/overlay/index.html) · [原片清单](manifest.csv) · [坐标明细与计算方法](https://github.com/cssn12333/NikonZ-AF-Lab/tree/main/research/z5ii)

## 先看 7740 的 M12

完整解压后，用浏览器打开 `overlay/index.html`，或将上方单页链接另存为 HTML 后打开。页面内嵌缩略图，无需安装软件或联网。建议先选 **7740 → M12**，切换图层或勾选“仅看选中点”。原片为 1:1 裁切，输出图像高 4,032 像素。

|坐标计算方法|横坐标 x|纵坐标 y|
|---|---:|---:|
|Focus Points，按完整画布再裁切|2,016|3,744|
|NFView|2,016|3,732|
|digiKam 多点公式|2,021.42|4,626.58|

坐标以输出图像像素为单位。第三个中心落在图像下边界之外。这里对照公开实现中的计算公式，尚无机内回放位置作校准，也没有据此判断应用最终画面、实际测距区域或照片清晰度。

## 样本构成

|压缩方式|1:1|16:9|DX|FX|
|---|---|---|---|---|
|高效率|7735|7736|7737|7738|
|高效率 ★|7740|7741|7742|7743|
|无损|7744|—|7746|7745|

11 份原片共 159,340,608 字节。原片的 AF-A 自动区域记录适合做位图、图像裁切和软件兼容性检查。个别解码器不能读取高效率压缩的 RAW 阵列，叠加页使用各文件的内嵌 JPEG 预览。相同场景和重复格点不能当作独立的对焦测试。

## 校验与来源

在本目录用 Python 3.9 或更新版本运行 `python -B verify.py`，会核对原片、文件清单和离线页的 SHA-256，并对照每张照片的编号、画幅与点数。无需下载库或访问相机。也可使用 [SHA256SUMS.txt](SHA256SUMS.txt) 独立校验。原始读取器和页面生成器见 [NikonZ-AF-Lab](https://github.com/cssn12333/NikonZ-AF-Lab/tree/main/af-lab/aflab)。

- **原始 NEF 和来自照片的缩略图**　来源为 [raw.pixls.us](https://raw.pixls.us/) 的 [公开目录](https://raw.pixls.us/json/getrepository.php?set=all)。逐份记录标注 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。[manifest.csv](manifest.csv) 给出每份原片的来源链接和库方哈希。文件按样本编号命名，字节保持原样。
- **元数据范围**　完整 NEF 保留来源文件中的拍摄时间、机身及镜头序列号等原始字段。只需要查看坐标时，可单独使用离线叠加页。页面内的缩略图已经重新编码，不包含原片 EXIF。

## 许可与引用

|取用的材料|适用范围|
|---|---|
|`nef/` 中的 11 份原片、`overlay/index.html` 中由这些照片生成的缩略图|来源照片沿用 [CC0 1.0](LICENSE)。可直接用于测试、研究、修改与再分发。署名属于自愿致谢，建议保留 [raw.pixls.us](https://raw.pixls.us/) 和样本编号以便核验。镜像维护者没有声称拥有原片著作权。|
|`verify.py` 和 `overlay/index.html` 的原创页面代码、样式及脚本|© 2026 cssn12333，采用 [MIT](LICENSES/MIT.txt)。分发代码副本或实质部分时保留版权声明和许可声明。|
|原创说明、图注、清单编排和嵌入的原创坐标汇编|© 2026 cssn12333，采用 [CC BY 4.0](LICENSES/CC-BY-4.0.txt)。分享时请保留署名和许可信息、提供来源与许可链接，并标明修改。单纯事实、来源照片和原始元数据的原有权利状态不变。|

完整转发离线页时，可同时附上本说明和 [LICENSES](LICENSES) 中的许可文本。只使用原片时，无需为页面代码或说明文字署名。CC0 不处理第三方的隐私权、商标权等其他权利。

**引用示例**（引用样本清单时）

> © 2026 cssn12333，[NikonZ-AF-Samples 样本清单](https://github.com/cssn12333/NikonZ-AF-Samples/blob/main/manifest.csv)，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。照片来源为 [raw.pixls.us](https://raw.pixls.us/)，[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。

Photos and their embedded thumbnails retain [CC0 1.0](LICENSE). Original software is [MIT](LICENSES/MIT.txt). Original documentation and compilation contributions are [CC BY 4.0](LICENSES/CC-BY-4.0.txt). The repository citation identifies the collection maintainer, not the photographer.
