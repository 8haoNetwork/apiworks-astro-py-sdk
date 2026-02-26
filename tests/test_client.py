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


def test_double_point_qry_json():
    q = DoublePointQry(
        user_list=[
            TimeAndLocation(birth_dt="1990-08-14 12:00:00", tz=8, longitude=116.4, latitude=39.9),
            TimeAndLocation(birth_dt="2025-02-26 12:00:00", tz=8, longitude=116.4, latitude=39.9),
        ]
    )
    d = q.model_dump(mode="json")
    assert len(d["user_list"]) == 2


def test_scope_qry_req():
    q = ScopeQryReq(
        birth_point=TimeAndLocation(birth_dt="1990-01-01 12:00:00", tz=8, longitude=116.4, latitude=39.9),
        transit_point=TimeAndLocation(birth_dt="2025-02-26 12:00:00", tz=8, longitude=116.4, latitude=39.9),
    )
    d = q.model_dump(mode="json")
    assert "birth_point" in d and "transit_point" in d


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
