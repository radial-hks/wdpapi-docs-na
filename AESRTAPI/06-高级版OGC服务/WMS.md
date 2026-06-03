# WMS

## 创建WMS图层

```javascript
const entityObj = new App.AesRTWMS({
  "url": "http://172.31.10.71:8081/geoserver/ows",
  "heads": {}, //[可选]
  "model": "replace", //cover:覆盖地形贴图, add:贴花,height: 高程
  "layerId": "ne:countries",  //图层ID
  "crs": "EPSG:4326",  //投影系
  "style": "default" //[可选]  图层样式（此参数为服务端定义）
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('wms', entityObj);

```

```
<div class="ql-table-wrapper" data-table-id="hpemf80675o" contenteditable="false"><table class="ql-table" data-table-id="hpemf80675o" data-full="true" cellpadding="0" cellspacing="0" style="margin-right: auto;"><colgroup data-table-id="hpemf80675o" data-full="true" contenteditable="false"><col width="20%" data-full="true" data-table-id="hpemf80675o" data-col-id="yppz02lxaaf"><col width="20%" data-full="true" data-table-id="hpemf80675o" data-col-id="hy114ltsyoj"><col width="20%" data-full="true" data-table-id="hpemf80675o" data-col-id="5p0wrkbytg5"><col width="20%" data-full="true" data-table-id="hpemf80675o" data-col-id="ly03dnjc7k"><col width="20%" data-full="true" data-table-id="hpemf80675o" data-col-id="hdoxlk4jzup"></colgroup><tbody data-table-id="hpemf80675o"><tr class="ql-table-row" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="yppz02lxaaf" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="yppz02lxaaf" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">参数名</strong></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="hy114ltsyoj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="hy114ltsyoj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">类型</strong></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="5p0wrkbytg5" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="5p0wrkbytg5" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">必填</strong></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="ly03dnjc7k" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="ly03dnjc7k" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">含义</strong></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="hdoxlk4jzup" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="wosxz1l3xb" data-col-id="hdoxlk4jzup" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><strong style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">备注</strong></p></div></td></tr><tr class="ql-table-row" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="yppz02lxaaf" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="yppz02lxaaf" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> url</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="hy114ltsyoj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="hy114ltsyoj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">string</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="5p0wrkbytg5" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="5p0wrkbytg5" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">是</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="ly03dnjc7k" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="ly03dnjc7k" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">WMS服务地址</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="hdoxlk4jzup" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="2twzpdzi0vd" data-col-id="hdoxlk4jzup" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">目前不支持自签HTTPS证书</span></p></div></td></tr><tr class="ql-table-row" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="yppz02lxaaf" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="yppz02lxaaf" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);"> heads</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="hy114ltsyoj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="hy114ltsyoj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">object</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="5p0wrkbytg5" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="5p0wrkbytg5" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">否</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="ly03dnjc7k" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="ly03dnjc7k" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">接口请求heads</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="hdoxlk4jzup" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="87lwnsdfmsx" data-col-id="hdoxlk4jzup" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">如果无需heads，可以省略</span></p></div></td></tr><tr class="ql-table-row" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="yppz02lxaaf" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="yppz02lxaaf" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">model</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="hy114ltsyoj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="hy114ltsyoj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">string</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="5p0wrkbytg5" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="5p0wrkbytg5" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">是</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="ly03dnjc7k" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="ly03dnjc7k" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">渲染模式</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="hdoxlk4jzup" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="02kt6te9gsgf" data-col-id="hdoxlk4jzup" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">cover: 覆盖地形贴图, add:平面渲染，height: 修改地形高程</span></p></div></td></tr><tr class="ql-table-row" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="yppz02lxaaf" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="yppz02lxaaf" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">layerId</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="hy114ltsyoj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="hy114ltsyoj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">string</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="5p0wrkbytg5" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="5p0wrkbytg5" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">是</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="ly03dnjc7k" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="ly03dnjc7k" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层ID</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="hdoxlk4jzup" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="oh5nzscir5" data-col-id="hdoxlk4jzup" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层ID，由服务端定义</span></p></div></td></tr><tr class="ql-table-row" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="yppz02lxaaf" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="yppz02lxaaf" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">crs</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="hy114ltsyoj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="hy114ltsyoj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">string</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="5p0wrkbytg5" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="5p0wrkbytg5" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">是</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="ly03dnjc7k" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="ly03dnjc7k" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">投影系</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="hdoxlk4jzup" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="xke79jww4pe" data-col-id="hdoxlk4jzup" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">支持EPSG:4326/3857/4490</span></p></div></td></tr><tr class="ql-table-row" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-wrap-tag="tbody"><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="yppz02lxaaf" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="yppz02lxaaf" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">style</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="hy114ltsyoj" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="hy114ltsyoj" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">string</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="5p0wrkbytg5" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="5p0wrkbytg5" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">否</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="ly03dnjc7k" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="ly03dnjc7k" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层样式</span></p></div></td><td class="ql-table-cell" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="hdoxlk4jzup" data-wrap-tag="tbody" rowspan="1" colspan="1"><div class="ql-table-cell-inner" data-table-id="hpemf80675o" data-row-id="h8qz49kodf" data-col-id="hdoxlk4jzup" data-rowspan="1" data-colspan="1" data-tag="td" data-wrap-tag="tbody" contenteditable="true"><p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">图层样式（此参数为服务端定义）</span></p></div></td></tr></tbody></table></div>
```

## 获取WMS图层列表

```javascript
const url = 'http://47.108.200.15:8080/geoserver/ows?service=WMS&version=1.3.0&request=GetCapabilities'

const res = await App.aesrt.GetWMSLayerList(url);

console.warn(res);
```

```
<p>返回内容：</p>
```

```javascript
{
    "success": true,
    "result": {
        "version": "1.3.0",
        "Service": {
            "Name": "WMS",
            "Title": "GeoServer Web Map Service",
            "Abstract": "A compliant implementation of WMS plus most of the SLD extension (dynamic styling). Can also generate PDF, SVG, KML, GeoRSS",
            "KeywordList": [
                "WMS",
                "GEOSERVER"
            ],
            "OnlineResource": "http://geoserver.org",
            "ContactInformation": {
                "ContactPersonPrimary": {
                    "ContactPerson": "Claudius Ptolomaeus",
                    "ContactOrganization": "OSGeo"
                },
                "ContactPosition": "Chief Geographer",
                "ContactAddress": {
                    "AddressType": "Work",
                    "Address": "",
                    "City": "Alexandria",
                    "StateOrProvince": "Egypt",
                    "PostCode": "",
                    "Country": "Roman Empire"
                },
                "ContactVoiceTelephone": "",
                "ContactFacsimileTelephone": "",
                "ContactElectronicMailAddress": "claudius.ptolomaeus@mercury.olympus.gov"
            },
            "Fees": "NONE",
            "AccessConstraints": "NONE"
        },
        "Capability": {
            "Request": {
                "GetCapabilities": {
                    "Format": [
                        "text/xml"
                    ],
                    "DCPType": [
                        {
                            "HTTP": {
                                "Get": {
                                    "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?SERVICE=WMS&"
                                },
                                "Post": {
                                    "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?SERVICE=WMS&"
                                }
                            }
                        }
                    ]
                },
                "GetMap": {
                    "Format": [
                        "image/png",
                        "application/atom+xml",
                        "application/json;type=utfgrid",
                        "application/pdf",
                        "application/rss+xml",
                        "application/vnd.google-earth.kml+xml",
                        "application/vnd.google-earth.kml+xml;mode=networklink",
                        "application/vnd.google-earth.kmz",
                        "image/geotiff",
                        "image/geotiff8",
                        "image/gif",
                        "image/jpeg",
                        "image/png; mode=8bit",
                        "image/svg+xml",
                        "image/tiff",
                        "image/tiff8",
                        "image/vnd.jpeg-png",
                        "image/vnd.jpeg-png8",
                        "text/html; subtype=openlayers",
                        "text/html; subtype=openlayers2",
                        "text/html; subtype=openlayers3"
                    ],
                    "DCPType": [
                        {
                            "HTTP": {
                                "Get": {
                                    "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?SERVICE=WMS&"
                                }
                            }
                        }
                    ]
                },
                "GetFeatureInfo": {
                    "Format": [
                        "text/plain",
                        "application/vnd.ogc.gml",
                        "text/xml",
                        "application/vnd.ogc.gml/3.1.1",
                        "text/xml; subtype=gml/3.1.1",
                        "text/html",
                        "application/json"
                    ],
                    "DCPType": [
                        {
                            "HTTP": {
                                "Get": {
                                    "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?SERVICE=WMS&"
                                }
                            }
                        }
                    ]
                }
            },
            "Exception": [
                "XML",
                "INIMAGE",
                "BLANK",
                "JSON"
            ],
            "Layer": {
                "Title": "GeoServer Web Map Service",
                "Abstract": "A compliant implementation of WMS plus most of the SLD extension (dynamic styling). Can also generate PDF, SVG, KML, GeoRSS",
                "CRS": [
                    "CRS:27",
                    "CRS:83",
                    "CRS:84",
                    "EPSG:4396"
                ],
                "EX_GeographicBoundingBox": [
                    -180,
                    -90,
                    180,
                    90
                ],
                "BoundingBox": [
                    {
                        "extent": [
                            -180,
                            -90,
                            180,
                            90
                        ],
                        "res": [
                            null,
                            null
                        ],
                        "crs": "CRS:84"
                    }
                ],
                "Layer": [
                    {
                        "Name": "spearfish",
                        "Title": "Spearfish",
                        "Abstract": "Spearfish City in Lawrence County, South Dakota\r\n\r\nThe area covered by the data set is in the vicinity of Spearfish and includes a majority of the Black Hills National Forest (i.e., Mount Rushmore).",
                        "KeywordList": [],
                        "CRS": [                    
                            "EPSG:26713",
                            "AUTO:42001",
                            "AUTO:42002",
                            "AUTO:42003",
                            "AUTO:42004"
                        ],
                        "EX_GeographicBoundingBox": [
                            -103.877932069774,
                            44.37253205619695,
                            -103.62280482877419,
                            44.50241740988299
                        ],
                        "BoundingBox": [
                            {
                                "extent": [
                                    -103.877932069774,
                                    44.37253205619695,
                                    -103.62280482877419,
                                    44.50241740988299
                                ],
                                "res": [
                                    null,
                                    null
                                ],
                                "crs": "CRS:84"
                            },
                            {
                                "extent": [
                                    589425.9342365642,
                                    4913959.224611808,
                                    609518.6719560538,
                                    4928082.949945881
                                ],
                                "res": [
                                    null,
                                    null
                                ],
                                "crs": "EPSG:26713"
                            }
                        ],
                        "Style": [
                            {
                                "Name": "default-style-spearfish",
                                "Title": "spearfish style",
                                "Abstract": "Default style for spearfish layer",
                                "LegendURL": [
                                    {
                                        "Format": "image/png",
                                        "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?service=WMS&version=1.3.0&request=GetLegendGraphic&format=image%2Fpng&width=20&height=20&layer=spearfish",
                                        "size": [
                                            20,
                                            20
                                        ]
                                    }
                                ]
                            }
                        ],
                        "queryable": true,
                        "opaque": false,
                        "noSubsets": false
                    },
                    {
                        "Name": "tasmania",
                        "Title": "Tasmania",
                        "Abstract": "Tasmania Australia from Digital Chart of the World.",
                        "KeywordList": [],
                        "CRS": [                  
                            "EPSG:26713",
                            "AUTO:42001",
                            "AUTO:42002",
                            "AUTO:42003",
                            "AUTO:42004"
                        ],
                        "EX_GeographicBoundingBox": [
                            143.83482400000003,
                            -43.648056,
                            148.47914100000003,
                            -39.573891
                        ],
                        "BoundingBox": [
                            {
                                "extent": [
                                    143.83482400000003,
                                    -43.648056,
                                    148.47914100000003,
                                    -39.573891
                                ],
                                "res": [
                                    null,
                                    null
                                ],
                                "crs": "CRS:84"
                            },
                            {
                                "extent": [
                                    -43.648056,
                                    143.83482400000003,
                                    -39.573891,
                                    148.47914100000003
                                ],
                                "res": [
                                    null,
                                    null
                                ],
                                "crs": "EPSG:4326"
                            }
                        ],
                        "Style": [
                            {
                                "Name": "default-style-tasmania",
                                "Title": "tasmania style",
                                "Abstract": "Default style for tasmania layer",
                                "LegendURL": [
                                    {
                                        "Format": "image/png",
                                        "OnlineResource": "http://47.108.200.15:8080/geoserver/ows?service=WMS&version=1.3.0&request=GetLegendGraphic&format=image%2Fpng&width=20&height=20&layer=tasmania",
                                        "size": [
                                            20,
                                            20
                                        ]
                                    }
                                ]
                            }
                        ],
                        "queryable": true,
                        "opaque": false,
                        "noSubsets": false
                    }
                ]
            }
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
const object = cache.get('wms');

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
const object = cache.get('wms');

const res = await object.SetLayerRotation(json);
```

## 将图层置于最上层

```
<p><span style="background-color: rgb(255, 255, 255); color: rgba(0, 0, 0, 0.85);">将图层显示到最上方,当模式为cover时有效</span></p>
```

```javascript
// 获取创建时缓存的对象
const object = cache.get('wms');
const res = await object.SetLayerToTop();
```
