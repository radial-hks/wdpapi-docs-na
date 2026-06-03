# 矢量SHP

## 创建矢量SHP图层

```javascript
const entityObj = new App.VectorFree({
  "url": "file:///D:/IBG/RTData/Shps/hainan4.shp", //支持本地绝对路径,本地相对路径,网络地址
  "type": "shp",
  "zType": "z", //z: 文件中的z值+z; z+m 文件中的z值+m值+z; none,不使用文件中的高度,只用z;目前只支持面
  "z": 1000, //如果是矢量线,点数据,需要对每个点单独计算高度叠加
  "geometryType": "polygon", //polygon, line, point
  "polygon": {
    "random": false,
    "symbolField": "GDP", //样式配置属性,置空时所有要素使用geoFeatureSymbolArray中的第一组样式
    "symbolScheme": "NumRange", //EqualStr, ContainStr, EqualNum, NumRange
    "polygonFeatures": [
      {
        "symbolParams": "0,200",
        "featureStyle": {
          "ploygonStyle": "block", //类型: box, stripe
          "filledColor": "ffaadeff", //多边形填充颜色
          "bOutline": true, //是否显示轮廓
          "outlineColor": "ff5d51ff", //轮廓颜色
          "outlineWidth": 1, //轮廓宽度
          "bExtrude": true, //是否拉伸
          "extrudeHeight": 9500, //图层整体拉伸高度
          "extrudeHeightField": "",
          "topColor": "ffde47ff",
          "bottomColor": "f4ff07ff",
          "sideColor": "6a4dfeff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "200,400",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "ffb68dff",
          "bOutline": true,
          "outlineColor": "4c33ffff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 6500,
          "extrudeHeightField": "",
          "topColor": "442bffff",
          "bottomColor": "ffa9f3ff",
          "sideColor": "ffaf97ff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "400,600",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "8627ffff",
          "bOutline": true,
          "outlineColor": "903fffff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 6500,
          "extrudeHeightField": "",
          "topColor": "dfabffff",
          "bottomColor": "1aff82ff",
          "sideColor": "2aff96ff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "600,800",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "ff250cff",
          "bOutline": true,
          "outlineColor": "82ff44ff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 3500,
          "extrudeHeightField": "",
          "topColor": "3ddcffff",
          "bottomColor": "1e93ffff",
          "sideColor": "4eff57ff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      },
      {
        "symbolParams": "800,1000",
        "featureStyle": {
          "ploygonStyle": "block",
          "filledColor": "deff16ff",
          "bOutline": true,
          "outlineColor": "c9ffe1ff",
          "outlineWidth": 1,
          "bExtrude": true,
          "extrudeHeight": 8500,
          "extrudeHeightField": "",
          "topColor": "d6ff32ff",
          "bottomColor": "ff6104ff",
          "sideColor": "6efffcff",
          "bShowTop": true,
          "bShowBottom": true,
          "bShowSides": true
        }
      }
    ]
  }
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('vector', entityObj);
```

## 高亮元素

```javascript
const json = {
  "fids": ["58", "61"], //元素id
  "bHighLight": true, //true: 高亮; false: 不高亮
  "color": "12fdffff", //颜色(HEXA颜色值)
}

// tip::: 获取创建时缓存的对象
const object = cache.get('vector');

const res = await object.SetFeatureHighLight(json);

console.log(res);
```

## 设置元素点击行为

```javascript
App.aesrt.SetLayerClickFree("Feature", (res) => {
  console.log(res);
});

// Feature 元素可点击
// Layer 图层可点击
// None 任何元素不可点击
```

## 删除实体

```javascript

const object = cache.get('vector');

const res = await object.Delete();

console.log(res);
```
