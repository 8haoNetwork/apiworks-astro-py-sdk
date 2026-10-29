"""七政四余（政余）response VOs。枚举类字段以 str 承接 stable key。"""
from __future__ import annotations

from typing import Dict, List, Optional

from pydantic import BaseModel, Field


class QizhengXiuDegreeVo(BaseModel):
    xiu: str = Field(..., description="二十八宿 key")
    degree: float = Field(..., description="宿内度")


class QizhengXiuSpanVo(BaseModel):
    xiu: str = Field(..., description="二十八宿 key")
    xiu_label: str = ""
    longitude_start: float
    longitude_end: float
    lord: str = Field(..., description="度主 key")
    lord_label: str = ""


class QizhengStarVo(BaseModel):
    key: str = Field(..., description="星曜 key")
    label: str = ""
    longitude: float
    speed: float
    palace_degree: float
    xiu_degree: QizhengXiuDegreeVo
    statuses: List[str] = Field(default_factory=list)
    status_labels: List[str] = Field(default_factory=list)
    dignities: List[str] = Field(default_factory=list)
    dignity_label: str = ""
    hua_yao: Optional[str] = None
    hua_yao_label: str = ""
    ten_god: Optional[str] = None
    ten_god_label: str = ""
    in_own_xiu: bool = False
    palace_index: int


class QizhengAspectVo(BaseModel):
    from_star: str
    to_star: str
    type: str
    type_label: str = ""
    angle: float
    orb: float


class QizhengPalaceVo(BaseModel):
    index: int
    key: str
    name: str = ""
    earthly_branch: str
    earthly_branch_label: str = ""
    spirit_stars: List[str] = Field(default_factory=list)
    spirit_star_labels: List[str] = Field(default_factory=list)
    flow_spirit_stars: List[str] = Field(default_factory=list)
    flow_spirit_star_labels: List[str] = Field(default_factory=list)
    changsheng: Optional[str] = None
    changsheng_label: str = ""


class QizhengMingDegreeVo(BaseModel):
    palace_degree: float
    xiu: str
    xiu_label: str = ""
    xiu_degree: float
    lord: str
    lord_label: str = ""
    lord_type_label: str = ""


class QizhengShenDegreeVo(BaseModel):
    palace_degree: float
    xiu: str
    xiu_label: str = ""
    xiu_degree: float
    earthly_branch: str
    earthly_branch_label: str = ""


class QizhengGraceRowVo(BaseModel):
    self_wx: str
    self_wx_label: str = ""
    grace: str
    grace_label: str = ""
    useful: str
    useful_label: str = ""
    foe: str
    foe_label: str = ""
    hardship: str
    hardship_label: str = ""


class QizhengGraceVo(BaseModel):
    degree: QizhengGraceRowVo
    palace: QizhengGraceRowVo


class QizhengPillarVo(BaseModel):
    stem: str
    branch: str
    stem_label: str = ""
    branch_label: str = ""
    gan_zhi: str = ""


class QizhengPillarsVo(BaseModel):
    year: QizhengPillarVo
    month: QizhengPillarVo
    day: QizhengPillarVo
    hour: QizhengPillarVo


class QizhengJieQiVo(BaseModel):
    name: str
    name_label: str = ""
    at: str


class QizhengTongXianSpanVo(BaseModel):
    years: int
    months: int
    days: int
    exit_date: str
    label: str = ""


class QizhengBasicVo(BaseModel):
    pillars: QizhengPillarsVo
    lunar_date: str = ""
    is_day: bool
    day_night_label: str = ""
    jie_qi: List[QizhengJieQiVo] = Field(default_factory=list)
    grace: QizhengGraceVo
    shen: QizhengShenDegreeVo
    tong_xian_span: QizhengTongXianSpanVo


class QizhengPatternVo(BaseModel):
    key: str
    type: str = Field(..., description="lucky | warning")
    name: str = ""
    description: str = ""


class QizhengDongweiSegmentVo(BaseModel):
    sequence: int
    palace_index: int
    palace_key: str
    earthly_branch: str
    span_years: float
    start_age: float
    end_age: float
    start_year: int
    end_year: int


class QizhengDingDuVo(BaseModel):
    longitude: float
    earthly_branch: str
    earthly_branch_label: str = ""
    palace_degree: float
    xiu: str
    xiu_label: str = ""
    xiu_degree: float
    lord: str
    lord_label: str = ""


class QizhengCurrentLimitsVo(BaseModel):
    xiao_xian: str
    xiao_xian_label: str = ""
    yue_xian: str
    yue_xian_label: str = ""
    fei_xian: str
    fei_xian_label: str = ""
    tong_xian: Optional[str] = None
    tong_xian_label: str = ""
    da_xian_palace: str
    da_xian_palace_label: str = ""
    da_xian_start_age: int
    da_xian_end_age: int
    chan_ri: str
    chan_ri_label: str = ""
    ding_du: QizhengDingDuVo


class QizhengLimitYearVo(BaseModel):
    age: int
    year: int
    gan_zhi: str = ""
    xiao_xian: str
    xiao_xian_label: str = ""
    fei_xian: str
    fei_xian_label: str = ""
    tong_xian: Optional[str] = None
    tong_xian_label: str = ""


class QizhengSpiritStarCatalogItemVo(BaseModel):
    key: str
    label: str = ""
    layer: str
    scopes: List[str] = Field(default_factory=list)
    implemented: bool
    primary: bool
    alias_of: Optional[str] = None
    default_visible_natal: bool
    default_visible_flow: bool
    ui_order: int


class QizhengSpiritStarCatalogVo(BaseModel):
    version: int = 1
    ui_columns: int = 6
    items: List[QizhengSpiritStarCatalogItemVo] = Field(default_factory=list)


class QizhengHuaYaoItemVo(BaseModel):
    key: str
    label: str = ""
    natal_star: str
    natal_star_label: str = ""
    flow_star: Optional[str] = None
    flow_star_label: str = ""


class QizhengHuaYaoGroupVo(BaseModel):
    primary: QizhengHuaYaoItemVo
    ten_god: Optional[QizhengHuaYaoItemVo] = None
    tags: List[QizhengHuaYaoItemVo] = Field(default_factory=list)


class QizhengReadingItemVo(BaseModel):
    kind: str
    key: str
    tone: str = "neutral"
    title: str = ""
    body: str = ""
    refs: Dict[str, str] = Field(default_factory=dict)


class QizhengReadingTimingVo(BaseModel):
    title: str = ""
    body: str = ""
    items: List[QizhengReadingItemVo] = Field(default_factory=list)


class QizhengReadingRelationVo(BaseModel):
    title: str = ""
    body: str = ""
    items: List[QizhengReadingItemVo] = Field(default_factory=list)


class QizhengReadingVo(BaseModel):
    summary: str = ""
    highlights: List[QizhengReadingItemVo] = Field(default_factory=list)
    timing: Optional[QizhengReadingTimingVo] = None
    relation: Optional[QizhengReadingRelationVo] = None


class QizhengNatalVo(BaseModel):
    """本命盘（不含行运）。"""
    gender: str
    birth_dt: str
    solar_dt: str
    basic: QizhengBasicVo
    ming: QizhengMingDegreeVo
    stars: List[QizhengStarVo] = Field(default_factory=list)
    palaces: List[QizhengPalaceVo] = Field(default_factory=list)
    xiu_spans: List[QizhengXiuSpanVo] = Field(default_factory=list)
    hua_yao_groups: List[QizhengHuaYaoGroupVo] = Field(default_factory=list)
    aspects: List[QizhengAspectVo] = Field(default_factory=list)
    patterns: List[QizhengPatternVo] = Field(default_factory=list)
    dongwei_segments: List[QizhengDongweiSegmentVo] = Field(default_factory=list)
    reading: Optional[QizhengReadingVo] = None


class QizhengChartVo(QizhengNatalVo):
    """本命 + 行运。"""
    target_dt: str
    flow_year_stem: str = ""
    flow_year_branch: str = ""
    flow_stars: List[QizhengStarVo] = Field(default_factory=list)
    flow_aspects: List[QizhengAspectVo] = Field(default_factory=list)
    current_limits: Optional[QizhengCurrentLimitsVo] = None
    limit_years: List[QizhengLimitYearVo] = Field(default_factory=list)


class QizhengComparisonVo(QizhengNatalVo):
    """比较盘：A 本命壳 + flow_* 承载 B。"""
    other_gender: str
    other_birth_dt: str
    other_solar_dt: str
    other_ming: QizhengMingDegreeVo
    flow_stars: List[QizhengStarVo] = Field(default_factory=list)
    flow_aspects: List[QizhengAspectVo] = Field(default_factory=list)
