"""
Sync/async HTTP client for ApiWorks API.
All requests send headers: X-App-Id, X-App-Key.
Returns strongly-typed ApiResp[T] for API endpoints.
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Type, TypeVar

import httpx
from pydantic import BaseModel

from .models import (
    ApiResp,
    AstroDataVo,
    AstroEventVo,
    AstroReportVo,
    BaziFlowQry,
    BaziFlowVO,
    BaziMatchQry,
    BaziMatchVO,
    BaziNatalQry,
    BaziNatalVO,
    BaziSummaryVO,
    DoublePointQry,
    DpTransitDateQry,
    LiurenQry,
    LiurenResultVo,
    MySignRespVo,
    NaksQry,
    NaksVo,
    QimenQry,
    QimenResultVo,
    QizhengChartVo,
    QizhengComparisonQry,
    QizhengComparisonVo,
    QizhengNatalQry,
    QizhengNatalVo,
    QizhengQry,
    QizhengSpiritStarCatalogVo,
    RomanticCreateQry,
    ScopeQryReq,
    ScopeRespVo,
    SignCompatVo,
    SignQry,
    SignVo,
    SinglePointQry,
    SpTransitDateQry,
    TogetherCreateQry,
    WealthCreateQry,
    WeeklyScopeCreateQry,
    YearlyScopeCreateQry,
    ZiweiChartVo,
    ZiweiDetailVo,
    ZiweiNatalQry,
    ZiweiNatalVo,
    ZiweiQry,
)

T = TypeVar("T")


def _json_body(model: BaseModel) -> dict[str, Any]:
    return model.model_dump(mode="json", exclude_none=False)


DEFAULT_BASE_URL = "https://cloud.apiworks.com/open/astro"


class AstroCloudClient:
    """
    Client for ApiWorks 星盘 API.

    Usage:
        client = AstroCloudClient(app_id="your-app-id", app_key="your-app-key")
        natal = client.chart_natal(SinglePointQry(birth_dt="1990-08-14 12:00:00", tz=8, longitude=116.4, latitude=39.9))
    """

    def __init__(
        self,
        app_id: str,
        app_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 30.0,
        headers: Optional[dict[str, str]] = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.app_id = app_id
        self.app_key = app_key
        self.timeout = timeout
        self._extra_headers = headers or {}

    def _headers(self) -> dict[str, str]:
        h = {"Content-Type": "application/json", "X-App-Id": self.app_id, "X-App-Key": self.app_key}
        h.update(self._extra_headers)
        return h

    def _request(
        self,
        method: str,
        path: str,
        *,
        json: Optional[dict[str, Any]] = None,
        params: Optional[dict[str, Any]] = None,
    ) -> dict[str, Any]:
        with httpx.Client(base_url=self.base_url, timeout=self.timeout) as c:
            r = c.request(
                method,
                path,
                json=json,
                params=params,
                headers=self._headers(),
            )
            r.raise_for_status()
            return r.json()

    def _parse_resp(self, raw: dict[str, Any], resp_type: Type[ApiResp[T]]) -> ApiResp[T]:
        """Parse raw JSON into ApiResp[T]."""
        return resp_type.model_validate(raw)

    # ----- Chart: single point -----

    def chart_natal(self, qry: SinglePointQry) -> ApiResp[AstroDataVo]:
        """POST /chart/natal - Natal chart."""
        return self._parse_resp(self._request("POST", "/chart/natal", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_current(self, qry: SinglePointQry) -> ApiResp[AstroDataVo]:
        """POST /chart/current - Current sky chart."""
        return self._parse_resp(self._request("POST", "/chart/current", json=_json_body(qry)), ApiResp[AstroDataVo])

    # ----- Chart: double point -----

    def chart_transit(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        """POST /chart/transit - Transit chart."""
        return self._parse_resp(self._request("POST", "/chart/transit", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_comparison(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        """POST /chart/comparison - Comparison chart."""
        return self._parse_resp(self._request("POST", "/chart/comparison", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_composite(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        """POST /chart/composite - Composite chart."""
        return self._parse_resp(self._request("POST", "/chart/composite", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_times_mid_point(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        """POST /chart/timesMidPoint - Midpoint chart."""
        return self._parse_resp(self._request("POST", "/chart/timesMidPoint", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_marks(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        """POST /chart/marks - Marks (Ma Ke) chart."""
        return self._parse_resp(self._request("POST", "/chart/marks", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_lunar_return(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        """POST /chart/lunarReturn - Lunar return chart."""
        return self._parse_resp(self._request("POST", "/chart/lunarReturn", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_solar_return(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        """POST /chart/solarReturn - Solar return chart."""
        return self._parse_resp(self._request("POST", "/chart/solarReturn", json=_json_body(qry)), ApiResp[AstroDataVo])

    # ----- Chart: single point + transit date -----

    def chart_triple_limit(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/tripleLimit - Triple limit chart."""
        return self._parse_resp(self._request("POST", "/chart/tripleLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_secondary_limit(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/secondaryLimit - Secondary progression chart."""
        return self._parse_resp(self._request("POST", "/chart/secondaryLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_firdaria(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/firdaria - Firdaria chart."""
        return self._parse_resp(self._request("POST", "/chart/firdaria", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_small_limit(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/smallLimit - Small limit chart."""
        return self._parse_resp(self._request("POST", "/chart/smallLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_solar_arc(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/solarArc - Solar arc chart."""
        return self._parse_resp(self._request("POST", "/chart/solarArc", json=_json_body(qry)), ApiResp[AstroDataVo])

    # ----- Chart: double point + transit date -----

    def chart_compose_triple_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/composeTripleLimit."""
        return self._parse_resp(self._request("POST", "/chart/composeTripleLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_compose_sec_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/composeSecLimit."""
        return self._parse_resp(self._request("POST", "/chart/composeSecLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_marks_triple_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/marksTripleLimit."""
        return self._parse_resp(self._request("POST", "/chart/marksTripleLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_marks_sec_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/marksSecLimit."""
        return self._parse_resp(self._request("POST", "/chart/marksSecLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_tmp_triple_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/tmpTripleLimit."""
        return self._parse_resp(self._request("POST", "/chart/tmpTripleLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    def chart_tmp_sec_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        """POST /chart/tmpSecLimit."""
        return self._parse_resp(self._request("POST", "/chart/tmpSecLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    # ----- Sign -----

    def my_sign(self, uid: str, qry: SignQry) -> ApiResp[MySignRespVo]:
        """POST /mySign/{uid} - My sign (requires birth point body)."""
        return self._parse_resp(
            self._request("POST", f"/mySign/{uid}", json=_json_body(qry)),
            ApiResp[MySignRespVo],
        )

    def signs_list(self, lang: Optional[str] = None) -> ApiResp[List[SignVo]]:
        """GET /signs - List all signs. Optional lang query (zh-Hans/zh-Hant/en)."""
        params = {"lang": lang} if lang else None
        return self._parse_resp(self._request("GET", "/signs", params=params), ApiResp[List[SignVo]])

    def sign_info(self, sign_id: str, lang: Optional[str] = None) -> ApiResp[SignVo]:
        """GET /signs/{sign_id} - Sign detail. Optional lang query."""
        params = {"lang": lang} if lang else None
        return self._parse_resp(
            self._request("GET", f"/signs/{sign_id}", params=params),
            ApiResp[SignVo],
        )

    def sign_compat(self, sign_id: str, lang: Optional[str] = None) -> ApiResp[Dict[str, List[SignCompatVo]]]:
        """GET /signs/{sign_id}/compat - Sign compatibility. Optional lang query."""
        params = {"lang": lang} if lang else None
        return self._parse_resp(
            self._request("GET", f"/signs/{sign_id}/compat", params=params),
            ApiResp[Dict[str, List[SignCompatVo]]],
        )

    # ----- Scope -----

    def scope_day(self, uid: str, qry: ScopeQryReq) -> ApiResp[ScopeRespVo]:
        """POST /scope/day/{uid} - Daily scope."""
        return self._parse_resp(self._request("POST", f"/scope/day/{uid}", json=_json_body(qry)), ApiResp[ScopeRespVo])

    def scope_week(self, uid: str, qry: ScopeQryReq) -> ApiResp[ScopeRespVo]:
        """POST /scope/week/{uid} - Weekly scope."""
        return self._parse_resp(self._request("POST", f"/scope/week/{uid}", json=_json_body(qry)), ApiResp[ScopeRespVo])

    def scope_month(self, uid: str, qry: ScopeQryReq) -> ApiResp[ScopeRespVo]:
        """POST /scope/month/{uid} - Monthly scope."""
        return self._parse_resp(self._request("POST", f"/scope/month/{uid}", json=_json_body(qry)), ApiResp[ScopeRespVo])

    def scope_year(self, uid: str, qry: ScopeQryReq) -> ApiResp[ScopeRespVo]:
        """POST /scope/year/{uid} - Yearly scope."""
        return self._parse_resp(self._request("POST", f"/scope/year/{uid}", json=_json_body(qry)), ApiResp[ScopeRespVo])

    # ----- Event -----

    def event_transit(self, qry: ScopeQryReq) -> ApiResp[AstroEventVo]:
        """POST /event/transit - Transit events."""
        return self._parse_resp(self._request("POST", "/event/transit", json=_json_body(qry)), ApiResp[AstroEventVo])

    # ----- Ziwei -----

    def ziwei_natal(self, qry: ZiweiNatalQry) -> ApiResp[ZiweiNatalVo]:
        """POST /ziwei/natal - Ziwei natal chart."""
        return self._parse_resp(self._request("POST", "/ziwei/natal", json=_json_body(qry)), ApiResp[ZiweiNatalVo])

    def ziwei_chart(self, qry: ZiweiQry) -> ApiResp[ZiweiChartVo]:
        """POST /ziwei/chart - Ziwei chart with limits."""
        return self._parse_resp(self._request("POST", "/ziwei/chart", json=_json_body(qry)), ApiResp[ZiweiChartVo])

    def ziwei_detail(self, qry: ZiweiQry) -> ApiResp[ZiweiDetailVo]:
        """POST /ziwei/detail - Ziwei chart with interpretation."""
        return self._parse_resp(self._request("POST", "/ziwei/detail", json=_json_body(qry)), ApiResp[ZiweiDetailVo])

    # ----- Naks -----

    def naks_relations(self, qry: NaksQry) -> ApiResp[NaksVo]:
        """POST /naks/relations - Naks (27 nakshatra) relations."""
        return self._parse_resp(self._request("POST", "/naks/relations", json=_json_body(qry)), ApiResp[NaksVo])

    # ----- Bazi -----

    def bazi_natal(self, qry: BaziNatalQry) -> ApiResp[BaziNatalVO]:
        """POST /bazi/natal - Bazi natal chart."""
        return self._parse_resp(self._request("POST", "/bazi/natal", json=_json_body(qry)), ApiResp[BaziNatalVO])

    def bazi_flow(self, qry: BaziFlowQry) -> ApiResp[BaziFlowVO]:
        """POST /bazi/flow - Bazi flow chart."""
        return self._parse_resp(self._request("POST", "/bazi/flow", json=_json_body(qry)), ApiResp[BaziFlowVO])

    def bazi_match(self, qry: BaziMatchQry) -> ApiResp[BaziMatchVO]:
        """POST /bazi/match - Bazi match (two persons)."""
        return self._parse_resp(self._request("POST", "/bazi/match", json=_json_body(qry)), ApiResp[BaziMatchVO])

    def bazi_summary(self, qry: BaziNatalQry) -> ApiResp[BaziSummaryVO]:
        """POST /bazi/summary - Bazi summary."""
        return self._parse_resp(self._request("POST", "/bazi/summary", json=_json_body(qry)), ApiResp[BaziSummaryVO])

    # ----- Sanshi: Qimen / Liuren -----

    def qimen(self, qry: QimenQry) -> ApiResp[QimenResultVo]:
        """POST /qimen - 奇门遁甲排盘."""
        return self._parse_resp(self._request("POST", "/qimen", json=_json_body(qry)), ApiResp[QimenResultVo])

    def liuren(self, qry: LiurenQry) -> ApiResp[LiurenResultVo]:
        """POST /liuren - 大六壬 / 金口诀排盘."""
        return self._parse_resp(self._request("POST", "/liuren", json=_json_body(qry)), ApiResp[LiurenResultVo])

    # ----- Qizheng (七政四余 / 政余) -----

    def zhengyu_natal(self, qry: QizhengNatalQry) -> ApiResp[QizhengNatalVo]:
        """POST /zhengyu/natal - 七政四余本命盘."""
        return self._parse_resp(
            self._request("POST", "/zhengyu/natal", json=_json_body(qry)),
            ApiResp[QizhengNatalVo],
        )

    def zhengyu_chart(self, qry: QizhengQry) -> ApiResp[QizhengChartVo]:
        """POST /zhengyu/chart - 七政四余排盘（本命+行运）."""
        return self._parse_resp(
            self._request("POST", "/zhengyu/chart", json=_json_body(qry)),
            ApiResp[QizhengChartVo],
        )

    def zhengyu_comparison(self, qry: QizhengComparisonQry) -> ApiResp[QizhengComparisonVo]:
        """POST /zhengyu/comparison - 七政四余比较盘."""
        return self._parse_resp(
            self._request("POST", "/zhengyu/comparison", json=_json_body(qry)),
            ApiResp[QizhengComparisonVo],
        )

    def zhengyu_spirit_stars_catalog(self, lang: Optional[str] = None) -> ApiResp[QizhengSpiritStarCatalogVo]:
        """GET /zhengyu/spirit-stars/catalog - 神煞目录."""
        params = {"lang": lang} if lang else None
        return self._parse_resp(
            self._request("GET", "/zhengyu/spirit-stars/catalog", params=params),
            ApiResp[QizhengSpiritStarCatalogVo],
        )

    # ----- Report -----

    def report_romantic(self, qry: RomanticCreateQry) -> ApiResp[AstroReportVo]:
        """POST /report/romantic - Romantic (peach blossom) report."""
        return self._parse_resp(self._request("POST", "/report/romantic", json=_json_body(qry)), ApiResp[AstroReportVo])

    def report_weekly_scope(self, qry: WeeklyScopeCreateQry) -> ApiResp[AstroReportVo]:
        """POST /report/weeklyScope - Weekly scope report."""
        return self._parse_resp(self._request("POST", "/report/weeklyScope", json=_json_body(qry)), ApiResp[AstroReportVo])

    def report_yearly_scope(self, qry: YearlyScopeCreateQry) -> ApiResp[AstroReportVo]:
        """POST /report/yearlyScope - Yearly scope report."""
        return self._parse_resp(self._request("POST", "/report/yearlyScope", json=_json_body(qry)), ApiResp[AstroReportVo])

    def report_together(self, qry: TogetherCreateQry) -> ApiResp[AstroReportVo]:
        """POST /report/together - Together (synastry) report."""
        return self._parse_resp(self._request("POST", "/report/together", json=_json_body(qry)), ApiResp[AstroReportVo])

    def report_wealth(self, qry: WealthCreateQry) -> ApiResp[AstroReportVo]:
        """POST /report/wealth - Wealth report."""
        return self._parse_resp(self._request("POST", "/report/wealth", json=_json_body(qry)), ApiResp[AstroReportVo])

    def report_get(self, uid: str, serial_no: str) -> ApiResp[AstroReportVo]:
        """GET /report/{uid}/{serial_no} - Get report JSON."""
        return self._parse_resp(self._request("GET", f"/report/{uid}/{serial_no}"), ApiResp[AstroReportVo])

    def report_get_html(self, uid: str, serial_no: str) -> bytes:
        """GET /report/{uid}/{serial_no}/html - Get report HTML (returns bytes)."""
        with httpx.Client(base_url=self.base_url, timeout=self.timeout) as c:
            r = c.get(
                f"/report/{uid}/{serial_no}/html",
                headers=self._headers(),
            )
            r.raise_for_status()
            return r.content


class AsyncAstroCloudClient(AstroCloudClient):
    """Async client; same API as AstroCloudClient but all methods are async (await)."""

    async def _request(
        self,
        method: str,
        path: str,
        *,
        json: Optional[dict[str, Any]] = None,
        params: Optional[dict[str, Any]] = None,
    ) -> dict[str, Any]:
        async with httpx.AsyncClient(base_url=self.base_url, timeout=self.timeout) as c:
            r = await c.request(
                method,
                path,
                json=json,
                params=params,
                headers=self._headers(),
            )
            r.raise_for_status()
            return r.json()

    async def chart_natal(self, qry: SinglePointQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/natal", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_current(self, qry: SinglePointQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/current", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_transit(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/transit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_comparison(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/comparison", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_composite(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/composite", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_times_mid_point(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/timesMidPoint", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_marks(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/marks", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_lunar_return(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/lunarReturn", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_solar_return(self, qry: DoublePointQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/solarReturn", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_triple_limit(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/tripleLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_secondary_limit(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/secondaryLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_firdaria(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/firdaria", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_small_limit(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/smallLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_solar_arc(self, qry: SpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/solarArc", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_compose_triple_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/composeTripleLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_compose_sec_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/composeSecLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_marks_triple_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/marksTripleLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_marks_sec_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/marksSecLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_tmp_triple_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/tmpTripleLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def chart_tmp_sec_limit(self, qry: DpTransitDateQry) -> ApiResp[AstroDataVo]:
        return self._parse_resp(await self._request("POST", "/chart/tmpSecLimit", json=_json_body(qry)), ApiResp[AstroDataVo])

    async def my_sign(self, uid: str, qry: SignQry) -> ApiResp[MySignRespVo]:
        return self._parse_resp(
            await self._request("POST", f"/mySign/{uid}", json=_json_body(qry)),
            ApiResp[MySignRespVo],
        )

    async def signs_list(self, lang: Optional[str] = None) -> ApiResp[List[SignVo]]:
        params = {"lang": lang} if lang else None
        return self._parse_resp(await self._request("GET", "/signs", params=params), ApiResp[List[SignVo]])

    async def sign_info(self, sign_id: str, lang: Optional[str] = None) -> ApiResp[SignVo]:
        params = {"lang": lang} if lang else None
        return self._parse_resp(
            await self._request("GET", f"/signs/{sign_id}", params=params),
            ApiResp[SignVo],
        )

    async def sign_compat(self, sign_id: str, lang: Optional[str] = None) -> ApiResp[Dict[str, List[SignCompatVo]]]:
        params = {"lang": lang} if lang else None
        return self._parse_resp(
            await self._request("GET", f"/signs/{sign_id}/compat", params=params),
            ApiResp[Dict[str, List[SignCompatVo]]],
        )

    async def scope_day(self, uid: str, qry: ScopeQryReq) -> ApiResp[ScopeRespVo]:
        return self._parse_resp(await self._request("POST", f"/scope/day/{uid}", json=_json_body(qry)), ApiResp[ScopeRespVo])

    async def scope_week(self, uid: str, qry: ScopeQryReq) -> ApiResp[ScopeRespVo]:
        return self._parse_resp(await self._request("POST", f"/scope/week/{uid}", json=_json_body(qry)), ApiResp[ScopeRespVo])

    async def scope_month(self, uid: str, qry: ScopeQryReq) -> ApiResp[ScopeRespVo]:
        return self._parse_resp(await self._request("POST", f"/scope/month/{uid}", json=_json_body(qry)), ApiResp[ScopeRespVo])

    async def scope_year(self, uid: str, qry: ScopeQryReq) -> ApiResp[ScopeRespVo]:
        return self._parse_resp(await self._request("POST", f"/scope/year/{uid}", json=_json_body(qry)), ApiResp[ScopeRespVo])

    async def event_transit(self, qry: ScopeQryReq) -> ApiResp[AstroEventVo]:
        return self._parse_resp(await self._request("POST", "/event/transit", json=_json_body(qry)), ApiResp[AstroEventVo])

    async def ziwei_natal(self, qry: ZiweiNatalQry) -> ApiResp[ZiweiNatalVo]:
        return self._parse_resp(await self._request("POST", "/ziwei/natal", json=_json_body(qry)), ApiResp[ZiweiNatalVo])

    async def ziwei_chart(self, qry: ZiweiQry) -> ApiResp[ZiweiChartVo]:
        return self._parse_resp(await self._request("POST", "/ziwei/chart", json=_json_body(qry)), ApiResp[ZiweiChartVo])

    async def ziwei_detail(self, qry: ZiweiQry) -> ApiResp[ZiweiDetailVo]:
        return self._parse_resp(await self._request("POST", "/ziwei/detail", json=_json_body(qry)), ApiResp[ZiweiDetailVo])

    async def naks_relations(self, qry: NaksQry) -> ApiResp[NaksVo]:
        return self._parse_resp(await self._request("POST", "/naks/relations", json=_json_body(qry)), ApiResp[NaksVo])

    async def bazi_natal(self, qry: BaziNatalQry) -> ApiResp[BaziNatalVO]:
        return self._parse_resp(await self._request("POST", "/bazi/natal", json=_json_body(qry)), ApiResp[BaziNatalVO])

    async def bazi_flow(self, qry: BaziFlowQry) -> ApiResp[BaziFlowVO]:
        return self._parse_resp(await self._request("POST", "/bazi/flow", json=_json_body(qry)), ApiResp[BaziFlowVO])

    async def bazi_match(self, qry: BaziMatchQry) -> ApiResp[BaziMatchVO]:
        return self._parse_resp(await self._request("POST", "/bazi/match", json=_json_body(qry)), ApiResp[BaziMatchVO])

    async def bazi_summary(self, qry: BaziNatalQry) -> ApiResp[BaziSummaryVO]:
        return self._parse_resp(await self._request("POST", "/bazi/summary", json=_json_body(qry)), ApiResp[BaziSummaryVO])

    async def qimen(self, qry: QimenQry) -> ApiResp[QimenResultVo]:
        return self._parse_resp(await self._request("POST", "/qimen", json=_json_body(qry)), ApiResp[QimenResultVo])

    async def liuren(self, qry: LiurenQry) -> ApiResp[LiurenResultVo]:
        return self._parse_resp(await self._request("POST", "/liuren", json=_json_body(qry)), ApiResp[LiurenResultVo])

    async def zhengyu_natal(self, qry: QizhengNatalQry) -> ApiResp[QizhengNatalVo]:
        return self._parse_resp(
            await self._request("POST", "/zhengyu/natal", json=_json_body(qry)),
            ApiResp[QizhengNatalVo],
        )

    async def zhengyu_chart(self, qry: QizhengQry) -> ApiResp[QizhengChartVo]:
        return self._parse_resp(
            await self._request("POST", "/zhengyu/chart", json=_json_body(qry)),
            ApiResp[QizhengChartVo],
        )

    async def zhengyu_comparison(self, qry: QizhengComparisonQry) -> ApiResp[QizhengComparisonVo]:
        return self._parse_resp(
            await self._request("POST", "/zhengyu/comparison", json=_json_body(qry)),
            ApiResp[QizhengComparisonVo],
        )

    async def zhengyu_spirit_stars_catalog(self, lang: Optional[str] = None) -> ApiResp[QizhengSpiritStarCatalogVo]:
        params = {"lang": lang} if lang else None
        return self._parse_resp(
            await self._request("GET", "/zhengyu/spirit-stars/catalog", params=params),
            ApiResp[QizhengSpiritStarCatalogVo],
        )

    async def report_romantic(self, qry: RomanticCreateQry) -> ApiResp[AstroReportVo]:
        return self._parse_resp(await self._request("POST", "/report/romantic", json=_json_body(qry)), ApiResp[AstroReportVo])

    async def report_weekly_scope(self, qry: WeeklyScopeCreateQry) -> ApiResp[AstroReportVo]:
        return self._parse_resp(await self._request("POST", "/report/weeklyScope", json=_json_body(qry)), ApiResp[AstroReportVo])

    async def report_yearly_scope(self, qry: YearlyScopeCreateQry) -> ApiResp[AstroReportVo]:
        return self._parse_resp(await self._request("POST", "/report/yearlyScope", json=_json_body(qry)), ApiResp[AstroReportVo])

    async def report_together(self, qry: TogetherCreateQry) -> ApiResp[AstroReportVo]:
        return self._parse_resp(await self._request("POST", "/report/together", json=_json_body(qry)), ApiResp[AstroReportVo])

    async def report_wealth(self, qry: WealthCreateQry) -> ApiResp[AstroReportVo]:
        return self._parse_resp(await self._request("POST", "/report/wealth", json=_json_body(qry)), ApiResp[AstroReportVo])

    async def report_get(self, uid: str, serial_no: str) -> ApiResp[AstroReportVo]:
        return self._parse_resp(await self._request("GET", f"/report/{uid}/{serial_no}"), ApiResp[AstroReportVo])

    async def report_get_html(self, uid: str, serial_no: str) -> bytes:
        async with httpx.AsyncClient(base_url=self.base_url, timeout=self.timeout) as c:
            r = await c.get(
                f"/report/{uid}/{serial_no}/html",
                headers=self._headers(),
            )
            r.raise_for_status()
            return r.content
