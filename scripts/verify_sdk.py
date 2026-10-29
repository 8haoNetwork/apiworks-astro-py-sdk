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

from apiworks_astro_sdk import (
    AstroCloudClient,
    AstroDataVo,
    QizhengChartVo,
    QizhengComparisonQry,
    QizhengComparisonVo,
    QizhengNatalQry,
    QizhengNatalVo,
    QizhengPersonQry,
    QizhengQry,
    SinglePointQry,
)
from apiworks_astro_sdk.models import ApiResp


def _fail(msg: str) -> None:
    print(f"  {msg}")
    sys.exit(1)


def _check_ok(name: str, resp: ApiResp) -> None:
    print(f"  code: {resp.code}, msg: {resp.msg}, exe_time: {resp.exe_time}")
    if resp.code != 0:
        _fail(f"{name} 返回非 0，请检查 app_id/app_key、开通范围或接口状态")
    if resp.data is None:
        _fail(f"{name} data 为空")


def verify_chart_natal(client: AstroCloudClient) -> None:
    print("调用 chart_natal（本命盘）...")
    try:
        resp: ApiResp[AstroDataVo] = client.chart_natal(
            SinglePointQry(
                birth_dt="1990-08-14 12:00:00",
                tz=8,
                longitude=116.4,
                latitude=39.9,
            )
        )
    except Exception as e:
        print(f"请求失败: {e}")
        sys.exit(1)

    _check_ok("chart_natal", resp)
    d: AstroDataVo = resp.data
    print(f"  data 类型: {type(d).__name__}")
    print(f"  planet 数量: {len(d.planet)}, house 数量: {len(d.house)}, sign 数量: {len(d.sign)}")
    if d.planet:
        p = d.planet[0]
        print(f"  第一条行星: {getattr(p, 'planet_name', None) or getattr(p, 'planet_cn', p.planet_en)} 经度 {p.longitude}")


def verify_zhengyu(client: AstroCloudClient) -> None:
    birth = "1973-09-05 05:48:31"
    natal_qry = QizhengNatalQry(birth_dt=birth, tz=8, gender="male", longitude=116.39, latitude=39.91)

    print("调用 zhengyu_natal（七政四余本命盘）...")
    try:
        natal_resp: ApiResp[QizhengNatalVo] = client.zhengyu_natal(natal_qry)
    except Exception as e:
        print(f"请求失败: {e}")
        sys.exit(1)
    _check_ok("zhengyu_natal", natal_resp)
    natal = natal_resp.data
    print(f"  data 类型: {type(natal).__name__}")
    print(f"  stars={len(natal.stars)}, palaces={len(natal.palaces)}, aspects={len(natal.aspects)}")

    print("调用 zhengyu_chart（七政四余排盘）...")
    try:
        chart_resp: ApiResp[QizhengChartVo] = client.zhengyu_chart(
            QizhengQry(
                birth_dt=birth,
                tz=8,
                gender="male",
                longitude=116.39,
                latitude=39.91,
                target_dt="2026-08-28 12:00:00",
            )
        )
    except Exception as e:
        print(f"请求失败: {e}")
        sys.exit(1)
    _check_ok("zhengyu_chart", chart_resp)
    chart = chart_resp.data
    print(f"  data 类型: {type(chart).__name__}")
    print(f"  target_dt={chart.target_dt}, flow_stars={len(chart.flow_stars)}, limit_years={len(chart.limit_years)}")

    print("调用 zhengyu_comparison（七政四余比较盘）...")
    try:
        cmp_resp: ApiResp[QizhengComparisonVo] = client.zhengyu_comparison(
            QizhengComparisonQry(
                user_list=[
                    QizhengPersonQry(birth_dt=birth, tz=8, gender="male", longitude=116.39, latitude=39.91),
                    QizhengPersonQry(
                        birth_dt="2000-06-15 12:00:00",
                        tz=8,
                        gender="female",
                        longitude=116.39,
                        latitude=39.91,
                    ),
                ]
            )
        )
    except Exception as e:
        print(f"请求失败: {e}")
        sys.exit(1)
    _check_ok("zhengyu_comparison", cmp_resp)
    cmp_ = cmp_resp.data
    print(f"  data 类型: {type(cmp_).__name__}")
    print(f"  other_birth_dt={cmp_.other_birth_dt}, flow_stars={len(cmp_.flow_stars)}, flow_aspects={len(cmp_.flow_aspects)}")


def main():
    app_id = os.environ.get("APIWORKS_APP_ID")
    app_key = os.environ.get("APIWORKS_APP_KEY")
    if not app_id or not app_key:
        print("请设置环境变量 APIWORKS_APP_ID 和 APIWORKS_APP_KEY")
        print("示例: APIWORKS_APP_ID=xxx APIWORKS_APP_KEY=xxx poetry run python scripts/verify_sdk.py")
        sys.exit(1)

    client = AstroCloudClient(app_id=app_id, app_key=app_key)
    verify_chart_natal(client)
    verify_zhengyu(client)
    print("验证通过，SDK 可用（含政余）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
