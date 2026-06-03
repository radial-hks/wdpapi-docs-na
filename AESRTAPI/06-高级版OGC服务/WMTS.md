# WMTS

## 创建WMTS图层

```javascript
const entityObj = new App.AesRTWMTS({
  "url": "http://172.31.10.107:18789/geoserver/gwc/service/wmts",
  "heads": {}, //[可选]
  "model": "add", //cover:覆盖地形贴图, add:贴花,height: 高程
  "layerId": "gisAPI:hainan_mainland",
  "crs": "EPSG:900913",
  "style": "polygon", //[可选]
  "tileMatrixLabels": [  //图层标签
    "EPSG:900913:0",
    "EPSG:900913:1",
    "EPSG:900913:2",
    "EPSG:900913:3",
    "EPSG:900913:4",
    "EPSG:900913:5",
    "EPSG:900913:6",
    "EPSG:900913:7",
    "EPSG:900913:8",
    "EPSG:900913:9",
    "EPSG:900913:10",
    "EPSG:900913:11",
    "EPSG:900913:12",
    "EPSG:900913:13",
    "EPSG:900913:14",
    "EPSG:900913:15",
    "EPSG:900913:16",
    "EPSG:900913:17",
    "EPSG:900913:18",
    "EPSG:900913:19",
    "EPSG:900913:20",
    "EPSG:900913:21",
    "EPSG:900913:22",
    "EPSG:900913:23",
    "EPSG:900913:24",
    "EPSG:900913:25",
    "EPSG:900913:26",
    "EPSG:900913:27",
    "EPSG:900913:28",
    "EPSG:900913:29",
    "EPSG:900913:30"
  ]
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('wmts', entityObj);
```

```
<div class="ql-table-wrapper" data-table-id="8pwxv9e8k2j" contenteditable="false"><table class="ql-table" data-table-id="8pwxv9e8k2j" data-full="true" cellpadding="0" cellspacing="0" style="margin-right: auto;"><colgroup data-table-id="8pwxv9e8k2j" data-full="true" contenteditable="false"><col width="20%" data-full="true" data-table-id="8pwxv9e8k2j" data-col-id="7t2p5ibsnj"><col width="20%" data-full="true" data-table-id="8pwxv9e8k2j" data-col-id="f7xnjkrwect"><col width="20%" data-full="true" data-table-id="8pwxv9e8k2j" data-col-id="jiz1mbsgod"><col width="20%" data-full="true" data-table-id="8pwxv9e8k2j" data-col-id="mjo5xrp59fd"><col width="20%" data-full="true" data-table-id="8pwxv9e8k2j" data-col-id="1frs1apnhg4"></colgroup><tbody data-table-id="8pwxv9e8k2j"><tr class="ql-table-row" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="7t2p5ibsnj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="7t2p5ibsnj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">参数名</strong></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="f7xnjkrwect" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="f7xnjkrwect" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">类型</strong></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="jiz1mbsgod" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="jiz1mbsgod" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">必填</strong></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="mjo5xrp59fd" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="mjo5xrp59fd" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">含义</strong></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="1frs1apnhg4" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="ecd6dta4a8n" data-col-id="1frs1apnhg4" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">备注</strong></p></div></td></tr><tr class="ql-table-row" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="7t2p5ibsnj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="7t2p5ibsnj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> url</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="f7xnjkrwect" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="f7xnjkrwect" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">string</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="jiz1mbsgod" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="jiz1mbsgod" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">是</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="mjo5xrp59fd" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="mjo5xrp59fd" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">WMTS服务地址</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="1frs1apnhg4" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="muuimtlpfpo" data-col-id="1frs1apnhg4" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">目前不支持自签HTTPS证书</span></p></div></td></tr><tr class="ql-table-row" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="7t2p5ibsnj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="7t2p5ibsnj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> heads</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="f7xnjkrwect" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="f7xnjkrwect" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">object</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="jiz1mbsgod" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="jiz1mbsgod" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">否</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="mjo5xrp59fd" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="mjo5xrp59fd" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">接口请求heads</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="1frs1apnhg4" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="k19xg56kg5" data-col-id="1frs1apnhg4" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">如果无需heads，可以省略</span></p></div></td></tr><tr class="ql-table-row" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="7t2p5ibsnj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="7t2p5ibsnj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">model</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="f7xnjkrwect" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="f7xnjkrwect" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">string</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="jiz1mbsgod" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="jiz1mbsgod" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">是</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="mjo5xrp59fd" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="mjo5xrp59fd" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">渲染模式</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="1frs1apnhg4" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="w9inkiivcvq" data-col-id="1frs1apnhg4" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> cover: 覆盖地形贴图, add:平面渲染，height: 修改地形高程</span></p></div></td></tr><tr class="ql-table-row" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="7t2p5ibsnj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="7t2p5ibsnj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">layerId</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="f7xnjkrwect" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="f7xnjkrwect" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">string</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="jiz1mbsgod" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="jiz1mbsgod" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">是</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="mjo5xrp59fd" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="mjo5xrp59fd" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层ID</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="1frs1apnhg4" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="1ekaaypq16g" data-col-id="1frs1apnhg4" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层ID，由服务端定义</span></p></div></td></tr><tr class="ql-table-row" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="7t2p5ibsnj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="7t2p5ibsnj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">crs</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="f7xnjkrwect" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="f7xnjkrwect" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">string</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="jiz1mbsgod" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="jiz1mbsgod" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">是</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="mjo5xrp59fd" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="mjo5xrp59fd" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">投影系</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="1frs1apnhg4" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="zkvnnzbzqeo" data-col-id="1frs1apnhg4" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">支持EPSG:4326/3857/4490/900913</span></p></div></td></tr><tr class="ql-table-row" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="7t2p5ibsnj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="7t2p5ibsnj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">tileMatrixLabels</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="f7xnjkrwect" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="f7xnjkrwect" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">object</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="jiz1mbsgod" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="jiz1mbsgod" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">是</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="mjo5xrp59fd" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="mjo5xrp59fd" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层标签</span></p></div></td><td class="ql-table-cell" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="1frs1apnhg4" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="8pwxv9e8k2j" data-row-id="bfbe5qicdz7" data-col-id="1frs1apnhg4" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层标签（此参数为服务端定义）</span></p><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">一般为  EPSG:XXXX:1-30或   1-30 </span></p></div></td></tr></tbody></table></div>
```

## 获取WMTS图层列表

```javascript
const url = 'https://t0.tianditu.gov.cn/img_w/wmts?request=GetCapabilities&service=wmts'
const res = await App.aesrt.GetWMTSLayerList(url);
console.log(res);
```

```
<p>回调：</p>
```

```javascript
{
  "success": true,
  "result": {
    "ServiceIdentification": {
      "Title": "GeoServer Web Map Tile Service",
      "Abstract": "A compliant implementation of WMTS service.",
      "ServiceType": "OGC WMTS",
      "ServiceTypeVersion": "1.0.0",
      "Fees": "NONE",
      "AccessConstraints": "NONE"
    },
    "ServiceProvider": {
      "ProviderName": "http://geoserver.org/com",
      "ProviderSite": "http://geoserver.org",
      "ServiceContact": {
        "IndividualName": "Claudius Ptolomaeus",
        "PositionName": "Chief Geographer",
        "ContactInfo": {
          "Address": {
            "City": "Alexandria",
            "Country": "Roman Empire",
            "ElectronicMailAddress": "claudius.ptolomaeus@mercury.olympus.gov"
          }
        }
      }
    },
    "OperationsMetadata": {
      "GetCapabilities": {
        "DCP": {
          "HTTP": {
            "Get": [
              {
                "href": "http://47.108.200.15:8080/geoserver/gwc/service/wmts?",
                "Constraint": [
                  {
                    "name": "GetEncoding",
                    "AllowedValues": {
                      "Value": [
                        "KVP"
                      ]
                    }
                  }
                ]
              }
            ]
          }
        }
      },
      "GetTile": {
        "DCP": {
          "HTTP": {
            "Get": [
              {
                "href": "http://47.108.200.15:8080/geoserver/gwc/service/wmts?",
                "Constraint": [
                  {
                    "name": "GetEncoding",
                    "AllowedValues": {
                      "Value": [
                        "KVP"
                      ]
                    }
                  }
                ]
              }
            ]
          }
        }
      },
      "GetFeatureInfo": {
        "DCP": {
          "HTTP": {
            "Get": [
              {
                "href": "http://47.108.200.15:8080/geoserver/gwc/service/wmts?",
                "Constraint": [
                  {
                    "name": "GetEncoding",
                    "AllowedValues": {
                      "Value": [
                        "KVP"
                      ]
                    }
                  }
                ]
              }
            ]
          }
        }
      }
    },
    "version": "1.0.0",
    "Contents": {
      "Layer": [
        {
          "Title": "Pk50095",
          "Abstract": "Pk50095 is a raster file accompanied by a spatial data file.",
          "WGS84BoundingBox": [
            12.99944682265046,
            46.722110379286,
            13.308182612644663,
            46.91359611878293
          ],
          "Identifier": "nurc:Pk50095",
          "Style": [
            {
              "Identifier": "raster",
              "LegendURL": [
                {
                  "format": "image/png",
                  "href": "http://47.108.200.15:8080/geoserver/ows?service=WMS&request=GetLegendGraphic&version=1.1.0&format=image%2Fpng&width=20&height=20&layer=nurc%3APk50095"
                }
              ],
              "isDefault": true
            }
          ],
          "Format": [
            "image/png",
            "image/jpeg"
          ],
          "TileMatrixSetLink": [
            {
              "TileMatrixSet": "EPSG:4326",
              "TileMatrixSetLimits": [
                {
                  "TileMatrix": "EPSG:4326:0",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 1,
                  "MaxTileCol": 1
                },
                {
                  "TileMatrix": "EPSG:4326:1",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 2,
                  "MaxTileCol": 2
                },
                {
                  "TileMatrix": "EPSG:4326:2",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 4,
                  "MaxTileCol": 4
                },
                {
                  "TileMatrix": "EPSG:4326:3",
                  "MinTileRow": 1,
                  "MaxTileRow": 1,
                  "MinTileCol": 8,
                  "MaxTileCol": 8
                },
                {
                  "TileMatrix": "EPSG:4326:4",
                  "MinTileRow": 3,
                  "MaxTileRow": 3,
                  "MinTileCol": 17,
                  "MaxTileCol": 17
                },
                {
                  "TileMatrix": "EPSG:4326:5",
                  "MinTileRow": 7,
                  "MaxTileRow": 7,
                  "MinTileCol": 34,
                  "MaxTileCol": 34
                },
                {
                  "TileMatrix": "EPSG:4326:6",
                  "MinTileRow": 15,
                  "MaxTileRow": 15,
                  "MinTileCol": 68,
                  "MaxTileCol": 68
                }
              ]
            }
          ],
          "ResourceURL": [
            {
              "format": "image/png",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/nurc:Pk50095/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}?format=image/png",
              "resourceType": "tile"
            },
            {
              "format": "image/jpeg",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/nurc:Pk50095/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}?format=image/jpeg",
              "resourceType": "tile"
            },
            {
              "format": "text/plain",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/nurc:Pk50095/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=text/plain",
              "resourceType": "FeatureInfo"
            }
          ]
        },
        {
          "Title": "Spearfish restricted areas",
          "Abstract": "Sample data from GRASS, restricted areas, Spearfish, South Dakota, USA",
          "WGS84BoundingBox": [
            -103.85050800698859,
            44.394454205976395,
            -103.7473505102483,
            44.4822481811633
          ],
          "Identifier": "sf:restricted",
          "Style": [
            {
              "Identifier": "polygon",
              "LegendURL": [
                {
                  "format": "image/png",
                  "href": "http://47.108.200.15:8080/geoserver/ows?service=WMS&request=GetLegendGraphic&version=1.1.0&format=image%2Fpng&width=20&height=20&layer=sf%3Arestricted&style=polygon"
                }
              ],
              "isDefault": false
            },
            {
              "Identifier": "restricted",
              "LegendURL": [
                {
                  "format": "image/png",
                  "href": "http://47.108.200.15:8080/geoserver/ows?service=WMS&request=GetLegendGraphic&version=1.1.0&format=image%2Fpng&width=20&height=20&layer=sf%3Arestricted"
                }
              ],
              "isDefault": true
            }
          ],
          "Format": [
            "image/png",
            "image/jpeg"
          ],
          "TileMatrixSetLink": [
            {
              "TileMatrixSet": "EPSG:4326",
              "TileMatrixSetLimits": [
                {
                  "TileMatrix": "EPSG:4326:0",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                },
                {
                  "TileMatrix": "EPSG:4326:1",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                }
              ]
            },
            {
              "TileMatrixSet": "EPSG:900913",
              "TileMatrixSetLimits": [
                {
                  "TileMatrix": "EPSG:900913:0",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                },
                {
                  "TileMatrix": "EPSG:900913:1",
                  "MinTileRow": 0,
                  "MaxTileRow": 0,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                },
                {
                  "TileMatrix": "EPSG:900913:2",
                  "MinTileRow": 1,
                  "MaxTileRow": 1,
                  "MinTileCol": 0,
                  "MaxTileCol": 0
                }
              ]
            }
          ],
          "ResourceURL": [
            {
              "format": "image/png",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}?format=image/png",
              "resourceType": "tile"
            },
            {
              "format": "image/jpeg",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}?format=image/jpeg",
              "resourceType": "tile"
            },
            {
              "format": "text/plain",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=text/plain",
              "resourceType": "FeatureInfo"
            },
            {
              "format": "application/vnd.ogc.gml",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=application/vnd.ogc.gml",
              "resourceType": "FeatureInfo"
            },
            {
              "format": "text/xml",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=text/xml",
              "resourceType": "FeatureInfo"
            },
            {
              "format": "application/vnd.ogc.gml/3.1.1",
              "template": "http://47.108.200.15:8080/geoserver/gwc/service/wmts/rest/sf:restricted/{style}/{TileMatrixSet}/{TileMatrix}/{TileRow}/{TileCol}/{J}/{I}?format=application/vnd.ogc.gml/3.1.1",
              "resourceType": "FeatureInfo"
            }
          ]
        }
      ],
      "TileMatrixSet": [
        {
          "Identifier": "EPSG:4326",
          "SupportedCRS": "urn:ogc:def:crs:EPSG::4326",
          "TileMatrix": [
            {
              "Identifier": "EPSG:4326:0",
              "ScaleDenominator": 279541132.0143589,
              "TopLeftCorner": [
                90,
                -180
              ],
              "TileWidth": 256,
              "TileHeight": 256,
              "MatrixWidth": 2,
              "MatrixHeight": 1
            },
            {
              "Identifier": "EPSG:4326:1",
              "ScaleDenominator": 139770566.00717944,
              "TopLeftCorner": [
                90,
                -180
              ],
              "TileWidth": 256,
              "TileHeight": 256,
              "MatrixWidth": 4,
              "MatrixHeight": 2
            }
          ]
        },
        {
          "Identifier": "EPSG:900913",
          "SupportedCRS": "urn:ogc:def:crs:EPSG::900913",
          "TileMatrix": [
            {
              "Identifier": "EPSG:900913:0",
              "ScaleDenominator": 559082263.9508929,
              "TopLeftCorner": [
                -20037508.34,
                20037508
              ],
              "TileWidth": 256,
              "TileHeight": 256,
              "MatrixWidth": 1,
              "MatrixHeight": 1
            },
            {
              "Identifier": "EPSG:900913:1",
              "ScaleDenominator": 279541131.97544646,
              "TopLeftCorner": [
                -20037508.34,
                20037508
              ],
              "TileWidth": 256,
              "TileHeight": 256,
              "MatrixWidth": 2,
              "MatrixHeight": 2
            }
          ]
        }
      ]
    }
  }
}
```

## 设置图层偏移

```
<p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层,当模式为add时有效</span></p>
```

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('wmts');

const res = await object.SetLayerOffset(json);
```

## 设置图层旋转

```
<p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">设置图层旋转,当模式为add时有效</span></p>
```

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('wmts');

const res = await object.SetLayerRotation(json);
```

## 将图层置于最上层

```
<p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">将图层显示到最上方,当模式为cover时有效</span></p>
```

```javascript
// 获取创建时缓存的对象
const object = cache.get('wmts');
const res = await object.SetLayerToTop();
```
