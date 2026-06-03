# OGC服务

## 创建WMS图层

```javascript
const entityObj = new App.AesRTWMSFree({
  "url": "http://172.31.10.107:18789/geoserver/ows",
  "heads": {}, //[可选]
  "layerId": "gisAPI:hainan_mainland",
  "crs": "EPSG:900913",
  "style": "" //[可选]
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('wms', entityObj);
```

## 设置图层偏移

```javascript
const json = [8000, 8000, 5000] //X,Y,Z轴偏移量(单位: m)

// 获取创建时缓存的对象
const object = cache.get('wms');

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
const object = cache.get('wms');

const res = await object.SetLayerRotation(json);
```

## 删除实体

```javascript

const object = cache.get('wms');

const res = await object.Delete();

console.log(res);
```
