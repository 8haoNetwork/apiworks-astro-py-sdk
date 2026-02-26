#!/usr/bin/env python3
"""
用真实接口验证 SDK 是否可用。
需要有效的 app_id / app_key，通过环境变量传入，避免写进代码。

用法:
  export APIWORKS_APP_ID="你的app_id"
  export APIWORKS_APP_KEY="你的app_key"
  poetry run python scripts/verify_sdk.py

或一行（替换成你的凭证）:
  APIWORKS_APP_ID=xxx APIWORKS_APP_KEY=xxx poetry run python scripts/verify_sdk.py
"""
import os
import sys

# 保证能 import 到 sdk（在项目根执行时）
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from apiworks_astro_sdk import AstroCloudClient, AstroDataVo, SinglePointQry
from apiworks_astro_sdk.models import ApiResp


def main():
    app_id = os.environ.get("APIWORKS_APP_ID")
    app_key = os.environ.get("APIWORKS_APP_KEY")
    if not app_id or not app_key:
        print("请设置环境变量 APIWORKS_APP_ID 和 APIWORKS_APP_KEY")
        print("示例: APIWORKS_APP_ID=xxx APIWORKS_APP_KEY=xxx poetry run python scripts/verify_sdk.py")
        sys.exit(1)

    client = AstroCloudClient(app_id=app_id, app_key=app_key)
    qry = SinglePointQry(
        birth_dt="1990-08-14 12:00:00",
        tz=8,
        longitude=116.4,
        latitude=39.9,
    )

    print("调用 chart_natal（本命盘）...")
    try:
        resp: ApiResp[AstroDataVo] = client.chart_natal(qry)
    except Exception as e:
        print(f"请求失败: {e}")
        sys.exit(1)

    print(f"  code: {resp.code}, msg: {resp.msg}, exe_time: {resp.exe_time}")
    if resp.code != 0:
        print("  接口返回非 0，请检查 app_id/app_key 或接口状态")
        sys.exit(1)

    if not resp.data:
        print("  data 为空")
        sys.exit(1)

    d: AstroDataVo = resp.data
    print(f"  data 类型: {type(d).__name__}")
    print(f"  planet 数量: {len(d.planet)}, house 数量: {len(d.house)}, sign 数量: {len(d.sign)}")
    if d.planet:
        p = d.planet[0]
        print(f"  第一条行星: {getattr(p, 'planet_cn', p.planet_en)} 经度 {getattr(p, 'longitude', '')}")
    print("验证通过，SDK 可用。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
