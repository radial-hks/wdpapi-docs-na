# 3DTiles

## 创建3DTiles图层

```javascript
const entityObj = new App.TilesFree({
  "url": "file:///D:/IBG/3DTiles/3DTiles/HNWN/3dt_Aes/tileset.json",
  "heads": {}, //[可选]
  "color": "fead6eff",
});

// tip::: 向场景中添加实体
const res = await App.Scene.Add(entityObj);
console.log(res);

// tip::: 缓存全局对象,用于后续操作
cache.set('tiles', entityObj);
```

## 删除实体

```javascript

const object = cache.get('tiles');

const res = await object.Delete();

console.log(res);
```
