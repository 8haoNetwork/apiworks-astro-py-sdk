"""Tests: import, request serialization, client headers, and typed response parsing (mocked)."""
from unittest.mock import patch

import pytest
from apiworks_astro_sdk import (
    AstroCloudClient,
    AsyncAstroCloudClient,
    AstroDataVo,
    SinglePointQry,
    DoublePointQry,
    TimeAndLocation,
    ScopeQryReq,
    BaziNatalQry,
    ZiweiNatalQry,
    NaksQry,
    NaksBirthInfo,
    ScopeRespVo,
    SignQry,
    QimenQry,
    LiurenQry,
    QimenResultVo,
    LiurenResultVo,
    QizhengNatalQry,
    QizhengQry,
    QizhengComparisonQry,
    QizhengPersonQry,
)
from apiworks_astro_sdk.models import ApiResp


# ----- 导入与基础构造 -----


def test_import():
    assert AstroCloudClient is not None
    assert AsyncAstroCloudClient is not None


def test_single_point_qry_json():
    q = SinglePointQry(
        birth_dt="1990-08-14 12:00:00",
        tz=8,
        longitude=116.4,
        latitude=39.9,
    )
    d = q.model_dump(mode="json")
    assert d["birth_dt"] == "1990-08-14 12:00:00"
    assert d["longitude"] == 116.4
    assert "bodies" in d
    assert d["lang"] == "zh-Hans"


def test_double_point_qry_json():
    q = DoublePointQry(
        user_list=[
            TimeAndLocation(birth_dt="1990-08-14 12:00:00", tz=8, longitude=116.4, latitude=39.9),
            TimeAndLocation(birth_dt="2025-02-26 12:00:00", tz=8, longitude=116.4, latitude=39.9),
        ],
        lang="en",
    )
    d = q.model_dump(mode="json")
    assert len(d["user_list"]) == 2
    assert d["lang"] == "en"


def test_scope_qry_req():
    q = ScopeQryReq(
        birth_point=TimeAndLocation(birth_dt="1990-01-01 12:00:00", tz=8, longitude=116.4, latitude=39.9),
        transit_point=TimeAndLocation(birth_dt="2025-02-26 12:00:00", tz=8, longitude=116.4, latitude=39.9),
        lang="zh-Hant",
    )
    d = q.model_dump(mode="json")
    assert "birth_point" in d and "transit_point" in d
    assert d["lang"] == "zh-Hant"


def test_qimen_liuren_qry_json():
    q = QimenQry(qry_dt="1999-10-17 21:00:00", tz=8, type="shijia", ju_method="chaibu")
    d = q.model_dump(mode="json")
    assert d["type"] == "shijia"
    assert d["lang"] == "zh-Hans"
    lq = LiurenQry(qry_dt="1999-10-17 21:00:00", type="daliuren", gui_method="tian")
    assert lq.model_dump(mode="json")["gui_method"] == "tian"


def test_qizheng_qry_json():
    q = QizhengNatalQry(birth_dt="1973-09-05 05:48:31", tz=8, gender="male")
    d = q.model_dump(mode="json")
    assert d["zodiac"] == "tropical"
    assert d["xiu_ruler"] == "modern"
    cq = QizhengQry(birth_dt="1973-09-05 05:48:31", tz=8, gender="male", target_dt="2026-08-28 12:00:00")
    assert cq.model_dump(mode="json")["target_dt"] == "2026-08-28 12:00:00"
    cmp_q = QizhengComparisonQry(
        user_list=[
            QizhengPersonQry(birth_dt="1973-09-05 05:48:31", tz=8, gender="male"),
            QizhengPersonQry(birth_dt="2000-06-15 12:00:00", tz=8, gender="female"),
        ]
    )
    assert len(cmp_q.model_dump(mode="json")["user_list"]) == 2


def test_client_headers():
    c = AstroCloudClient(app_id="app1", app_key="key1", base_url="http://test")
    h = c._headers()
    assert h["X-App-Id"] == "app1"
    assert h["X-App-Key"] == "key1"
    assert "Content-Type" in h


def test_api_resp_construct():
    r = ApiResp(code=0, msg=None, data={"key": "value"}, exe_time=0.1)
    assert r.code == 0
    assert r.data == {"key": "value"}


# ----- 强类型响应解析（mock 不请求真实接口）-----


def test_chart_natal_returns_typed_astro_data_vo():
    """chart_natal 应返回 ApiResp[AstroDataVo]，且 data 可解析为强类型。"""
    fake_json = {
        "code": 0,
        "msg": None,
        "data": {"sign": [], "planet": [], "house": []},
        "exe_time": 0.12,
    }
    with patch.object(AstroCloudClient, "_request", return_value=fake_json):
        client = AstroCloudClient(app_id="a", app_key="k", base_url="http://test")
        resp = client.chart_natal(SinglePointQry(birth_dt="1990-08-14 12:00:00", tz=8, longitude=116.4, latitude=39.9))
    assert resp.code == 0
    assert resp.exe_time == 0.12
    assert resp.data is not None
    assert isinstance(resp.data, AstroDataVo)
    assert resp.data.planet == []
    assert resp.data.house == []
    assert resp.data.sign == []


def test_scope_day_returns_typed_scope_resp_vo():
    """scope_day 应返回 ApiResp[ScopeRespVo]，且 data 可解析。"""
    fake_json = {
        "code": 0,
        "msg": None,
        "data": {"scope_info": [], "luck_info": [], "corpus": []},
        "exe_time": 0.0,
    }
    with patch.object(AstroCloudClient, "_request", return_value=fake_json):
        client = AstroCloudClient(app_id="a", app_key="k", base_url="http://test")
        qry = ScopeQryReq(
            birth_point=TimeAndLocation(birth_dt="1990-01-01 12:00:00", tz=8, longitude=116.4, latitude=39.9),
            transit_point=TimeAndLocation(birth_dt="2025-02-26 12:00:00", tz=8, longitude=116.4, latitude=39.9),
        )
        resp = client.scope_day("user-1", qry)
    assert resp.code == 0
    assert resp.data is not None
    assert isinstance(resp.data, ScopeRespVo)
    assert resp.data.scope_info == []
    assert resp.data.luck_info == []
    assert resp.data.corpus == []


def test_error_response_parses_without_data():
    """服务端返回 code!=0 时仍应解析为 ApiResp，data 可为 None。"""
    fake_json = {"code": 1, "msg": "参数错误", "data": None, "exe_time": 0.0}
    with patch.object(AstroCloudClient, "_request", return_value=fake_json):
        client = AstroCloudClient(app_id="a", app_key="k", base_url="http://test")
        resp = client.chart_natal(SinglePointQry(birth_dt="1990-08-14 12:00:00", tz=8, longitude=116.4, latitude=39.9))
    assert resp.code == 1
    assert resp.msg == "参数错误"
    assert resp.data is None


@pytest.mark.asyncio
async def test_async_chart_natal_returns_typed():
    """Async 客户端 chart_natal 同样应返回强类型 ApiResp[AstroDataVo]。"""
    fake_json = {
        "code": 0,
        "msg": None,
        "data": {"sign": [], "planet": [], "house": []},
        "exe_time": 0.0,
    }

    async def mock_request(*args, **kwargs):
        return fake_json

    with patch.object(AsyncAstroCloudClient, "_request", side_effect=mock_request):
        client = AsyncAstroCloudClient(app_id="a", app_key="k", base_url="http://test")
        resp = await client.chart_natal(SinglePointQry(birth_dt="1990-08-14 12:00:00", tz=8, longitude=116.4, latitude=39.9))
    assert resp.code == 0
    assert resp.data is not None
    assert isinstance(resp.data, AstroDataVo)


def test_my_sign_sends_body():
    """my_sign 应提交 SignQry 请求体。"""
    fake_json = {
        "code": 0,
        "msg": None,
        "data": {
            "hidden_skill": "",
            "matched_signs": "",
            "luck_info": [],
            "scope_prefer": "",
            "scope_avoid": "",
            "scope_summary": "",
            "sign_explains": [],
        },
        "exe_time": 0.0,
    }
    with patch.object(AstroCloudClient, "_request", return_value=fake_json) as mock_req:
        client = AstroCloudClient(app_id="a", app_key="k", base_url="http://test")
        qry = SignQry(birth_dt="1990-08-14 12:00:00", tz=8, longitude=116.4, latitude=39.9, lang="en")
        client.my_sign("u1", qry)
    args, kwargs = mock_req.call_args
    assert args[0] == "POST"
    assert args[1] == "/mySign/u1"
    assert kwargs["json"]["lang"] == "en"


def test_qimen_returns_typed():
    """qimen 应返回 ApiResp[QimenResultVo]。"""
    fake_json = {
        "code": 0,
        "msg": None,
        "data": {
            "input_time": "1999-10-17 21:00:00",
            "lunar": "己卯年九月初九亥时",
            "pai_fa": {
                "digest": "时家·拆补·转盘",
                "qiju_type": "时家",
                "ju_method": "拆补",
                "pai_method": "转盘",
            },
            "type": "时家",
            "ju_method": "拆补",
            "pai_method": "转盘",
            "jie_qi_prev": {"name": "寒露", "jiaojie_local": "1999-10-08 12:00:00"},
            "jie_qi_next": {"name": "霜降", "jiaojie_local": "1999-10-24 00:00:00"},
            "year_pillar": {"label": "己卯年", "kong_wang": "申酉"},
            "month_pillar": {"label": "甲戌月", "kong_wang": "申酉"},
            "day_pillar": {"label": "丁丑日", "kong_wang": "戌亥"},
            "year_gan_zhi": "己卯",
            "month_gan_zhi": "甲戌",
            "day_gan_zhi": "丁丑",
            "pan_variant": "shijia_chaibu",
            "yin_yang": "yang",
            "ju_display": "阳4局",
            "solar_term": "寒露",
            "jiu_gong": {},
        },
        "exe_time": 0.01,
    }
    with patch.object(AstroCloudClient, "_request", return_value=fake_json):
        client = AstroCloudClient(app_id="a", app_key="k", base_url="http://test")
        resp = client.qimen(QimenQry(qry_dt="1999-10-17 21:00:00", tz=8))
    assert resp.code == 0
    assert isinstance(resp.data, QimenResultVo)
    assert resp.data.pan_variant == "shijia_chaibu"


def test_zhengyu_natal_sends_body():
    """zhengyu_natal 应 POST /zhengyu/natal 并带上请求体。"""
    fake_json = {"code": 1, "msg": "mocked", "data": None, "exe_time": 0.0}
    with patch.object(AstroCloudClient, "_request", return_value=fake_json) as mock_req:
        client = AstroCloudClient(app_id="a", app_key="k", base_url="http://test")
        client.zhengyu_natal(QizhengNatalQry(birth_dt="1973-09-05 05:48:31", tz=8, gender="male"))
    args, kwargs = mock_req.call_args
    assert args[0] == "POST"
    assert args[1] == "/zhengyu/natal"
    assert kwargs["json"]["gender"] == "male"
    assert kwargs["json"]["xiu_ruler"] == "modern"


def test_liuren_returns_typed():
    """liuren 应返回 ApiResp[LiurenResultVo]。"""
    fake_json = {
        "code": 0,
        "msg": None,
        "data": {
            "input_time": "1999-10-17 21:00:00",
            "lunar": "己卯年九月初九亥时",
            "type": "大六壬",
            "gui_method": "天贵",
            "solar_term": "寒露",
            "jie_qi_prev": {"name": "寒露", "jiaojie_local": "1999-10-08 12:00:00"},
            "jie_qi_next": {"name": "霜降", "jiaojie_local": "1999-10-24 00:00:00"},
            "year_pillar": {"label": "己卯年", "kong_wang": "申酉"},
            "month_pillar": {"label": "甲戌月", "kong_wang": "申酉"},
            "day_pillar": {"label": "丁丑日", "kong_wang": "戌亥"},
            "hour_pillar": {"label": "辛亥时", "kong_wang": "寅卯"},
            "year_gan_zhi": "己卯",
            "month_gan_zhi": "甲戌",
            "day_gan_zhi": "丁丑",
            "shi_gan_zhi": "辛亥",
            "yue_jiang": "寅",
            "yue_jiang_name": "功曹",
            "shi": "亥",
            "tian_pan": {},
            "di_pan": {},
            "tian_jiang": {},
            "tian_jiang_on_earth": {},
            "si_ke": [],
            "san_chuan": [],
        },
        "exe_time": 0.01,
    }
    with patch.object(AstroCloudClient, "_request", return_value=fake_json):
        client = AstroCloudClient(app_id="a", app_key="k", base_url="http://test")
        resp = client.liuren(LiurenQry(qry_dt="1999-10-17 21:00:00"))
    assert resp.code == 0
    assert isinstance(resp.data, LiurenResultVo)
    assert resp.data.gui_method == "天贵"
