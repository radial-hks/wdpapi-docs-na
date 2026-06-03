# GeoTiff

## 创建GeoTiff图层

```javascript
const entityObj = new App.AesRTTiff({
  "url": "http://47.108.200.15:8089/hainan_mainlan_mercator.tif",
  "style": "tiff", //[可选]
  "model": "cover", //cover:覆盖地形贴图, add:贴花, height: 高程
  "tiffPresets": {
    "colorRamp": [  //色阶
      "a56ffeff",
      "ff2bf4ff",
      "cab1ffff",
      "2cffb7ff",
      "06fefaff"
    ],
    "minValue": 0,   //归一化最小值
    "maxValue": 30,  //归一化最大值
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('tiff', entityObj);
```

```
<div class="ql-table-wrapper" data-table-id="2gfv19na22a" contenteditable="false"><table class="ql-table" data-table-id="2gfv19na22a" data-full="true" cellpadding="0" cellspacing="0" style="margin-right: auto;"><colgroup data-table-id="2gfv19na22a" data-full="true" contenteditable="false"><col width="20%" data-full="true" data-table-id="2gfv19na22a" data-col-id="relxuz5q69p"><col width="20%" data-full="true" data-table-id="2gfv19na22a" data-col-id="1o4pb9r4j5b"><col width="20%" data-full="true" data-table-id="2gfv19na22a" data-col-id="0yhj97rgawc"><col width="20%" data-full="true" data-table-id="2gfv19na22a" data-col-id="15o6blgete3"><col width="20%" data-full="true" data-table-id="2gfv19na22a" data-col-id="l9koxkjv15"></colgroup><tbody data-table-id="2gfv19na22a"><tr class="ql-table-row" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="relxuz5q69p" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="relxuz5q69p" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">参数名</strong></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="1o4pb9r4j5b" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="1o4pb9r4j5b" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">类型</strong></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="0yhj97rgawc" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="0yhj97rgawc" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">必填</strong></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="15o6blgete3" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="15o6blgete3" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">含义</strong></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="l9koxkjv15" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="c4hkgl3no8e" data-col-id="l9koxkjv15" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">备注</strong></p></div></td></tr><tr class="ql-table-row" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="relxuz5q69p" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="relxuz5q69p" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> url</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="1o4pb9r4j5b" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="1o4pb9r4j5b" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> string</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="0yhj97rgawc" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="0yhj97rgawc" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 是</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="15o6blgete3" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="15o6blgete3" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">WCS服务地址</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="l9koxkjv15" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ld48io23a6" data-col-id="l9koxkjv15" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 目前不支持自签的HTTPS证书</span></p></div></td></tr><tr class="ql-table-row" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="relxuz5q69p" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="relxuz5q69p" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">coverage</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="1o4pb9r4j5b" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="1o4pb9r4j5b" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> string</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="0yhj97rgawc" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="0yhj97rgawc" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 是</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="15o6blgete3" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="15o6blgete3" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层名称</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="l9koxkjv15" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="kvmo8w3biho" data-col-id="l9koxkjv15" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 图层名称，服务端定义</span></p></div></td></tr><tr class="ql-table-row" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="relxuz5q69p" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="relxuz5q69p" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">heads</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="1o4pb9r4j5b" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="1o4pb9r4j5b" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> string</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="0yhj97rgawc" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="0yhj97rgawc" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 否</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="15o6blgete3" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="15o6blgete3" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">请求头</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="l9koxkjv15" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="ypz2yshl4dn" data-col-id="l9koxkjv15" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 可选参数</span></p></div></td></tr><tr class="ql-table-row" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="relxuz5q69p" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="relxuz5q69p" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">model</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="1o4pb9r4j5b" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="1o4pb9r4j5b" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> string</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="0yhj97rgawc" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="0yhj97rgawc" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 是</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="15o6blgete3" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="15o6blgete3" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 渲染模式</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="l9koxkjv15" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="3513v808ba2" data-col-id="l9koxkjv15" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> cover: 覆盖地形贴图, add:平面渲染，height: 修改地形高程</span></p></div></td></tr><tr class="ql-table-row" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="relxuz5q69p" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="relxuz5q69p" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">tiffPresets</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="1o4pb9r4j5b" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="1o4pb9r4j5b" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> object</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="0yhj97rgawc" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="0yhj97rgawc" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 是</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="15o6blgete3" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="15o6blgete3" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 颜色插值预设</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="l9koxkjv15" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="lb27xgu5rd" data-col-id="l9koxkjv15" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">单位：m</span></p></div></td></tr><tr class="ql-table-row" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="relxuz5q69p" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="relxuz5q69p" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">tiffPresets.colorRamp</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="1o4pb9r4j5b" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="1o4pb9r4j5b" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> array</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="0yhj97rgawc" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="0yhj97rgawc" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 是</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="15o6blgete3" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="15o6blgete3" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 插值色阶</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="l9koxkjv15" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="tujoq9xmnlt" data-col-id="l9koxkjv15" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">目前只支持线性插值，单波段时有效</span></p></div></td></tr><tr class="ql-table-row" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="relxuz5q69p" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="relxuz5q69p" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">minValue</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="1o4pb9r4j5b" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="1o4pb9r4j5b" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> string</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="0yhj97rgawc" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="0yhj97rgawc" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 是</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="15o6blgete3" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="15o6blgete3" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 归一化最小值</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="l9koxkjv15" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="iaugz2zpsz9" data-col-id="l9koxkjv15" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> </span></p></div></td></tr><tr class="ql-table-row" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="relxuz5q69p" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="relxuz5q69p" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">minValue</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="1o4pb9r4j5b" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="1o4pb9r4j5b" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> string</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="0yhj97rgawc" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="0yhj97rgawc" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 是</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="15o6blgete3" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="15o6blgete3" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> 归一化最大值</span></p></div></td><td class="ql-table-cell" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="l9koxkjv15" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="2gfv19na22a" data-row-id="hl868qrot8v" data-col-id="l9koxkjv15" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><br></p></div></td></tr></tbody></table></div>
```

## 显示/隐藏图层

```javascript
const object = cache.get('tiff');

const res = await object.SetLayerVisible(false);

//true: 显示; false: 隐藏
```

## 聚焦到图层

```javascript
const json = {
  "rotation": {
    "pitch": -60, //俯仰角;取值范围[-90~0]
    "yaw": 0, //偏航角;取值范围[-180~180](0:东; 90:南; -90:北)
    "roll": 0 //翻滚角;取值范围[-180~180]
  },
  "distanceFactor": 0.2, //视野参数范围[0.1~1]; 占满屏幕百分比
  "flyTime": 1 //过渡时长(单位:秒)
};

// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerFocus(json);
```

## 设置图层偏移

```
<p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层,当模式为add时有效</span></p>
```

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: cm)

// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerOffset(json);
```

## 设置图层旋转

```javascript
const json = {
  "rotation": {
    "pitch": 0, //俯仰角;取值范围[-180~180]
    "yaw": 30, //偏航角;取值范围[-180~180]
    "roll": 0 //翻滚角;取值范围[-180~180]
  }
};

// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerRotation(json);
```

## 将图层置于最上层

```
<p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">将图层显示到最上方,当模式为cover时有效</span></p>
```

```javascript
// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.SetLayerToTop();
```

## 获取图层信息

```javascript
// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.GetLayerInfo();
```

## 删除图层

```javascript
// 获取创建时缓存的对象
const object = cache.get('tiff');

const res = await object.Delete();
```
