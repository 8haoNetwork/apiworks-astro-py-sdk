"""Response VOs for ApiWorks API. Deserialization-only, aligned with server DTOs."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

# ----- Chart (AstroDataVo and nested) -----


class SignGuardian(BaseModel):
    planet_code: str = Field(..., description="行星代码")
    planet_en: str = Field(..., description="行星英文名")
    planet_cn: str = Field(..., description="行星中文名")
    planet_name: str = Field("", description="行星本地化名称（随 lang）")
    planet_font: str = Field(..., description="行星字体")


class SignPlanetArray(BaseModel):
    planet_code: str = Field(..., description="行星代码")
    planet_en: str = Field(..., description="行星英文名")
    planet_cn: str = Field(..., description="行星中文名")
    planet_name: str = Field("", description="行星本地化名称（随 lang）")
    longitude: float = Field(..., description="行星黄道经度")
    house_id: int = Field(..., description="行星所在宫位ID")
    speed: float = Field(..., description="行星速度")
    planet_font: str = Field(..., description="行星字体")
    deg: int = Field(..., description="度")
    min: int = Field(..., description="分")
    sec: int = Field(..., description="秒")
    sign_id: int = Field(..., description="星座ID（废弃，请用外层 ChartSignVo）")
    sign_en: str = Field(..., description="星座英文名（废弃）")
    sign_cn: str = Field(..., description="星座中文名（废弃）")
    sign_font: str = Field(..., description="星座字体（废弃）")


class ChartSignVo(BaseModel):
    sign_id: int = Field(..., description="星座ID")
    sign_en: str = Field(..., description="星座英文名")
    sign_cn: str = Field(..., description="星座中文名")
    sign_name: str = Field("", description="星座本地化名称（随 lang）")
    sign_font: str = Field(..., description="星座字体")
    sign_attribute: List[str] = Field(default_factory=list, description="星座属性")
    sign_guardian: List[SignGuardian] = Field(default_factory=list, description="守护星列表")
    planet_array: List[SignPlanetArray] = Field(default_factory=list, description="星座内行星列表")


class PlanetAllowDegree(BaseModel):
    planet_code: str = Field(..., description="对方行星代码")
    planet_en: str = Field(..., description="对方行星英文名")
    planet_cn: str = Field(..., description="对方行星中文名")
    planet_name: str = Field("", description="对方行星本地化名称（随 lang）")
    planet_font: str = Field(..., description="对方行星字体")
    current_longitude: float = Field(..., description="对方行星当前黄道经度")
    asp_angle: int = Field(..., description="相位角度")
    in_out: str = Field(..., description="入相/出相")
    deg: int = Field(..., description="度")
    min: int = Field(..., description="分")
    sec: int = Field(..., description="秒")


class PlanetSignInfo(BaseModel):
    deg: int = Field(..., description="度")
    min: int = Field(..., description="分")
    sec: int = Field(..., description="秒")
    sign_id: int = Field(..., description="星座ID")
    sign_en: str = Field(..., description="星座英文名")
    sign_cn: str = Field(..., description="星座中文名")
    sign_name: str = Field("", description="星座本地化名称（随 lang）")
    sign_font: str = Field(..., description="星座字体")


class PlanetVo(BaseModel):
    sign: PlanetSignInfo = Field(..., description="行星所在星座信息")
    planet_en: str = Field(..., description="行星英文名")
    planet_code: str = Field(..., description="行星代码")
    planet_cn: str = Field(..., description="行星中文名")
    planet_name: str = Field("", description="行星本地化名称（随 lang）")
    longitude: float = Field(..., description="行星黄道经度")
    house_id: int = Field(..., description="行星所在宫位ID")
    speed: float = Field(..., description="行星速度")
    planet_font: str = Field(..., description="行星字体")
    house_longitude: float = Field(..., description="宫头黄道经度")
    house_deg: int = Field(..., description="宫头度数")
    house_min: int = Field(..., description="宫头分数")
    house_sec: int = Field(..., description="宫头秒数")
    planet_allow_degree: List[PlanetAllowDegree] = Field(default_factory=list, description="相位容许度列表")


class HouseSignInfo(BaseModel):
    deg: int = Field(..., description="度")
    min: int = Field(..., description="分")
    sec: int = Field(..., description="秒")
    sign_id: int = Field(..., description="星座ID")
    sign_en: str = Field(..., description="星座英文名")
    sign_cn: str = Field(..., description="星座中文名")
    sign_name: str = Field("", description="星座本地化名称（随 lang）")
    sign_font: str = Field(..., description="星座字体")


class MainPlanet(BaseModel):
    planet_code: str = Field(..., description="行星代码")
    planet_en: str = Field(..., description="行星英文名")
    planet_cn: str = Field(..., description="行星中文名")
    planet_name: str = Field("", description="行星本地化名称（随 lang）")
    planet_font: str = Field(..., description="行星字体")


class HousePlanetArray(BaseModel):
    deg: int = Field(..., description="度")
    min: int = Field(..., description="分")
    sec: int = Field(..., description="秒")
    longitude: float = Field(..., description="行星黄道经度")
    planet_code: str = Field(..., description="行星代码")
    planet_en: str = Field(..., description="行星英文名")
    planet_cn: str = Field(..., description="行星中文名")
    planet_name: str = Field("", description="行星本地化名称（随 lang）")
    planet_font: str = Field(..., description="行星字体")


class HouseVo(BaseModel):
    sign: HouseSignInfo = Field(..., description="宫头所在星座信息")
    longitude: float = Field(..., description="宫头黄道经度")
    house_id: int = Field(..., description="宫位ID")
    house_life: str = Field(..., description="宫位名称")
    main_planet: List[MainPlanet] = Field(default_factory=list, description="宫主星列表")
    planet_array: List[HousePlanetArray] = Field(default_factory=list, description="宫位内行星列表")


class AttributePlanet(BaseModel):
    planet_en: str = Field(..., description="行星英文名")
    planet_code: str = Field(..., description="行星代码")
    planet_cn: str = Field(..., description="行星中文名")
    planet_name: str = Field("", description="行星本地化名称（随 lang）")
    longitude: float = Field(..., description="行星黄道经度")
    house_id: int = Field(..., description="行星所在宫位ID")
    speed: float = Field(..., description="行星速度")
    planet_font: str = Field(..., description="行星字体")
    deg: int = Field(..., description="度")
    min: int = Field(..., description="分")
    sec: int = Field(..., description="秒")
    sign_id: int = Field(..., description="星座ID")
    sign_en: str = Field(..., description="星座英文名")
    sign_cn: str = Field(..., description="星座中文名")
    sign_name: str = Field("", description="星座本地化名称（随 lang）")
    sign_font: str = Field(..., description="星座字体")


class AttributeVo(BaseModel):
    fire: List[AttributePlanet] = Field(default_factory=list, description="火象星座")
    soil: List[AttributePlanet] = Field(default_factory=list, description="土象星座")
    wind: List[AttributePlanet] = Field(default_factory=list, description="风象星座")
    water: List[AttributePlanet] = Field(default_factory=list, description="水象星座")
    standard: List[AttributePlanet] = Field(default_factory=list, description="本位星座")
    fixed: List[AttributePlanet] = Field(default_factory=list, description="固定星座")
    change: List[AttributePlanet] = Field(default_factory=list, description="变动星座")


class CorpusVo(BaseModel):
    chartType: str = Field(..., description="星盘类型")
    from_cn: str = Field(..., description="主体对象中文名")
    to_cn: str = Field(..., description="客体对象中文名")
    from_en: str = Field(..., description="主体对象英文名")
    to_en: str = Field(..., description="客体对象英文名")
    from_name: str = Field("", description="主体对象本地化名称（随 lang）")
    to_name: str = Field("", description="客体对象本地化名称（随 lang）")
    type: str = Field(..., description="语料类型")
    asp_angle: Optional[int] = None
    occurred_at_ts: Optional[int] = None
    in_out: Optional[str] = None
    start_days: Optional[int] = None
    start_days_desc: Optional[str] = None
    remain_days: Optional[int] = None
    remain_days_desc: Optional[str] = None
    jx_type: Optional[str] = None
    tip: Optional[str] = None
    title: str = Field(..., description="星象标题")
    content: str = Field(..., description="语料内容")


class ImpactInfo(BaseModel):
    """运势语料对维度的影响倾向。"""
    key: str = Field(..., description="维度 key，如 love/study")
    cn_name: str = Field(..., description="维度本地化名")
    trend: str = Field(..., description="up | down")


class ScopeInterpretVo(BaseModel):
    """运势语料（含 impact_info）。"""
    chartType: str = Field(..., description="星盘类型")
    from_cn: str = Field(..., description="主体对象中文名")
    to_cn: str = Field(..., description="客体对象中文名")
    from_en: str = Field(..., description="主体对象英文名")
    to_en: str = Field(..., description="客体对象英文名")
    from_name: str = Field("", description="主体对象本地化名称（随 lang）")
    to_name: str = Field("", description="客体对象本地化名称（随 lang）")
    type: str = Field(..., description="语料类型")
    in_out: Optional[str] = None
    occurred_at_ts: Optional[int] = None
    start_days: Optional[int] = None
    start_days_desc: Optional[str] = None
    remain_days: Optional[int] = None
    remain_days_desc: Optional[str] = None
    total_span_days: Optional[int] = None
    jx_type: Optional[str] = None
    tip: Optional[str] = None
    title: str = Field(..., description="星象标题")
    content: str = Field(..., description="语料内容")
    impact_info: List[ImpactInfo] = Field(default_factory=list)


class AstroDataVo(BaseModel):
    sign: List[ChartSignVo] = Field(default_factory=list, description="星座信息")
    planet: List[PlanetVo] = Field(default_factory=list, description="行星信息")
    house: List[HouseVo] = Field(default_factory=list, description="宫位信息")
    attribute: Optional[AttributeVo] = None
    planet_second: Optional[List[PlanetVo]] = None
    corpus: Optional[List[CorpusVo]] = None
    svg: Optional[str] = None
    firdaria: Optional[Dict[str, Any]] = None
    smalllimit: Optional[Dict[str, Any]] = None
    param: Optional[Dict[str, Any]] = None
    extra: Optional[Dict[str, Any]] = None


# ----- Ziwei -----


class TransformInfo(BaseModel):
    mutagen_type: str = Field(..., description="四化星类型")
    transform_type: str = Field(..., description="四化星变换类型")


class Star(BaseModel):
    name: str = Field(..., description="星曜名称")
    type: str = Field(..., description="星曜类型")
    brightness: Optional[str] = None


class StarWithMutagen(BaseModel):
    name: str = Field(..., description="星曜名称")
    type: str = Field(..., description="星曜类型")
    brightness: Optional[str] = None
    transform_types: List[TransformInfo] = Field(default_factory=list, description="四化星变换类型")


class PalaceMutagenItem(BaseModel):
    star_name: str = Field(..., description="星曜名称")
    palace_index: int = Field(..., ge=0, le=11, description="宫位索引")
    mutagen_type: str = Field(..., description="四化星类型")


class NatalPalace(BaseModel):
    index: int = Field(..., ge=0, le=11)
    name: str = Field(..., description="宫位名称")
    heavenly_stem: str = Field(..., description="宫位天干")
    earthly_branch: str = Field(..., description="宫位地支")
    major_stars: List[StarWithMutagen] = Field(default_factory=list)
    minor_stars: List[StarWithMutagen] = Field(default_factory=list)
    adj_stars: List[Star] = Field(default_factory=list)
    life_12_star: str = Field(..., description="长生十二神")
    spirit_stars: List[str] = Field(default_factory=list)
    range_start: Optional[int] = None
    range_end: Optional[int] = None
    in_range: bool = False
    decadal: List[int] = Field(default_factory=list)
    mutagen_infos: List[PalaceMutagenItem] = Field(default_factory=list)


class HoroscopePalace(BaseModel):
    index: int = Field(..., ge=0, le=11)
    name: str = Field(..., description="宫位名称")
    spirit_stars: List[str] = Field(default_factory=list)
    dynamic_stars: List[str] = Field(default_factory=list)


class NatalHoroscope(BaseModel):
    mutagen_stars: Dict[str, str] = Field(default_factory=dict)
    palaces: List[NatalPalace] = Field(..., description="本命宫位列表")


class Horoscope(BaseModel):
    mutagen_stars: Dict[str, str] = Field(default_factory=dict)
    palaces: List[HoroscopePalace] = Field(default_factory=list)


class Pattern(BaseModel):
    name: str = Field(..., description="格局名称")
    description: str = Field(..., description="格局描述")


class ZiweiNatalVo(BaseModel):
    gender: str = Field(..., description="性别")
    birth_date: str = Field(..., description="出生日期时间")
    solar_date: str = Field(..., description="真太阳时")
    lunar_date: str = Field(..., description="农历日期")
    lunar_ganzhi: str = Field(..., description="农历四柱")
    solar_term_ganzhi: str = Field(..., description="节气四柱")
    zodiac: str = Field(..., description="生肖")
    five_elements_class: str = Field(..., description="五行局")
    natal_palace_idx: int = Field(..., description="命宫")
    body_palace_idx: int = Field(..., description="身宫")
    soul_lord: str = Field(..., description="命主")
    body_lord: str = Field(..., description="身主")
    birth_year_doujun: str = Field(..., description="子年斗君")
    natal: NatalHoroscope = Field(..., description="本命运限数据")
    patterns: List[Pattern] = Field(default_factory=list, description="命盘格局列表")


class ZiweiChartVo(ZiweiNatalVo):
    current_year_doujun: str = Field(..., description="流年斗君")
    decadal: Optional[Horoscope] = None
    yearly: Optional[Horoscope] = None
    monthly: Optional[Horoscope] = None
    daily: Optional[Horoscope] = None
    hourly: Optional[Horoscope] = None


class StarInterpretation(BaseModel):
    star_name: str = Field(..., description="星耀名称")
    palace_name: str = Field(..., description="宫位名称")
    interpretation: str = Field(..., description="解读内容")


class ZiweiDetailVo(ZiweiChartVo):
    natal_star_interps: List[StarInterpretation] = Field(default_factory=list)
    decadal_star_interps: List[StarInterpretation] = Field(default_factory=list)
    yearly_star_interps: List[StarInterpretation] = Field(default_factory=list)
    monthly_star_interps: List[StarInterpretation] = Field(default_factory=list)
    daily_star_interps: List[StarInterpretation] = Field(default_factory=list)
    hourly_star_interps: List[StarInterpretation] = Field(default_factory=list)


# ----- Bazi -----


class PillarInfo(BaseModel):
    type: str = Field(..., description="四柱类型")
    tg: str = Field(..., description="天干")
    dz: str = Field(..., description="地支")
    gan_shen: str = Field(..., description="干神")
    gan_shen_short: str = Field(..., description="干神简称")
    zhi_shen: List[str] = Field(default_factory=list, description="支神")
    zhi_shen_short: List[str] = Field(default_factory=list, description="支神简称")
    cang_gan_wx: List[str] = Field(default_factory=list, description="藏干五行")
    cang_gan_zs: List[str] = Field(default_factory=list, description="藏干支神")
    na_yin: str = Field(..., description="纳音")
    kong_wang: str = Field(..., description="空亡")
    di_shi: str = Field(..., description="地势")
    zi_zuo: str = Field(..., description="自坐")
    shen_sha: List[str] = Field(default_factory=list, description="神煞")


class FlowInfo(BaseModel):
    type: str = Field(..., description="四柱类型")
    key: str = Field(..., description="流盘关键字")
    sub_key: Optional[str] = None
    tg: str = Field(..., description="天干")
    tg_shen_sha: str = Field(..., description="天干神煞")
    dz: str = Field(..., description="地支")
    dz_shen_sha: str = Field(..., description="地支神煞")
    is_current: bool = Field(..., description="是否为当前时段")


class WxInfo(BaseModel):
    wx: str = Field(..., description="五行")
    is_day_master: bool = Field(..., description="是否为日主")
    ratio: float = Field(..., description="比例")
    shi_shen: List[str] = Field(default_factory=list, description="十神")


class BaziNatalVO(BaseModel):
    birth_dt: str = Field(..., description="出生时间")
    birth_solar_dt: str = Field(..., description="真太阳时")
    birth_solar_term: str = Field(..., description="出生节气")
    tg_chong_ke: List[str] = Field(default_factory=list, description="天干冲克")
    dz_chong_ke: List[str] = Field(default_factory=list, description="地支冲克")
    pillars: List[PillarInfo] = Field(..., description="四柱信息")
    flow_start_dt: str = Field(..., description="大运开始时间")
    flow_decadal: List[FlowInfo] = Field(default_factory=list, description="大运信息")
    wang_xiang: List[str] = Field(default_factory=list, description="旺相囚死")


class BaziFlowVO(BaseModel):
    target_dt: str = Field(..., description="目标日期时间")
    pillars: List[PillarInfo] = Field(default_factory=list)
    flow_start_dt: str = Field(..., description="大运开始时间")
    flow_decadal: List[FlowInfo] = Field(default_factory=list)
    flow_year: List[FlowInfo] = Field(default_factory=list)
    flow_month: List[FlowInfo] = Field(default_factory=list)
    flow_day: List[FlowInfo] = Field(default_factory=list)
    flow_hour: List[FlowInfo] = Field(default_factory=list)
    tg_chong_ke: List[str] = Field(default_factory=list)
    dz_chong_ke: List[str] = Field(default_factory=list)
    flow_tg_chong_ke: List[str] = Field(default_factory=list)
    flow_dz_chong_ke: List[str] = Field(default_factory=list)


class BaziSummaryVO(BaseModel):
    general_desc: str = Field(..., description="总体描述")
    wx_info: List[WxInfo] = Field(default_factory=list, description="五行信息")
    yin_yang: str = Field(..., description="阴阳属性")
    yin_yang_desc: str = Field(..., description="阴阳属性描述")
    qiang_ruo: str = Field(..., description="强弱属性")
    qiang_ruo_desc: str = Field(..., description="强弱属性描述")
    ge_ju: str = Field(..., description="格局")
    ge_ju_desc: str = Field(..., description="格局描述")
    xi_yong_shen: List[str] = Field(default_factory=list, description="喜用五行")
    ji_yong_shen: List[str] = Field(default_factory=list, description="忌用五行")
    lucky_info: Dict[str, str] = Field(default_factory=dict, description="幸运信息")
    qi_he_partner: str = Field(..., description="契合伴侣信息")
    qi_he_partner_desc: str = Field(..., description="契合伴侣描述")


class BaziMatchVO(BaseModel):
    your_natal: BaziNatalVO = Field(..., description="你的八字命盘")
    other_natal: BaziNatalVO = Field(..., description="对方八字命盘")
    interpretation: str = Field(..., description="合盘解读")


# ----- Scope -----


class ScopeTotalVo(BaseModel):
    label: str = Field(..., description="标签")
    val: float = Field(..., description="运势分数 0-100")
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    tips: Optional[str] = None


class ScopeInfoVo(BaseModel):
    label: str = Field(..., description="标签")
    icon: str = Field(..., description="图标URL")
    color: str = Field(..., description="颜色值")
    val: float = Field(..., description="运势分数")
    content: str = Field(..., description="运势内容")


class LuckInfoVo(BaseModel):
    label: str = Field(..., description="标签")
    val: str = Field(..., description="值")
    icon: str = Field(..., description="图标URL")


class SignScopeVo(BaseModel):
    sign_name: str = Field(default="", description="星座英文名")
    sign_icon: str = Field(default="", description="星座图标URL")


class CommentVo(BaseModel):
    prefer: str = Field(default="", description="运势偏好")
    avoid: str = Field(default="", description="运势避免")
    summary: str = Field(default="", description="运势总结")


class ScopeRespVo(BaseModel):
    scope_total: Optional[ScopeTotalVo] = None
    scope_info: List[ScopeInfoVo] = Field(default_factory=list)
    luck_info: List[LuckInfoVo] = Field(default_factory=list)
    sign_info: Optional[SignScopeVo] = None
    comment: Optional[CommentVo] = None
    corpus: List[ScopeInterpretVo] = Field(default_factory=list, description="运势语料")


# ----- Report -----


class AstroReportVo(BaseModel):
    type: str = Field(default="Romantic", description="报告类型")
    serial_no: Optional[str] = None
    qry_date: Optional[str] = None
    status: Optional[str] = None
    content: Optional[str] = None


# ----- Event -----


class AstroEventVo(BaseModel):
    chart_type: str = Field(..., description="星盘类型")
    asp_type: str = Field(..., description="星象类型")
    from_obj: str = Field(..., description="源星体")
    to_obj: str = Field(..., description="目标星体")
    event_type: Optional[str] = Field(None, description="星象事件类型 In/Out")
    occurred_at: str = Field(..., description="时间字符串")


# ----- Sign -----


class SignExplainVo(BaseModel):
    label: str = Field(..., description="标签")
    pl: str = Field(..., description="行星中文名")
    sign: str = Field(..., description="星座中文名")
    tag: str = Field(..., description="标签类型")
    tag_img: str = Field(..., description="标签图片URL")
    summary: Any = Field(..., description="详细描述")


class MySignRespVo(BaseModel):
    hidden_skill: str = Field(..., description="隐藏技能")
    matched_signs: str = Field(..., description="匹配的星座")
    luck_info: List[LuckInfoVo] = Field(default_factory=list)
    scope_prefer: str = Field(..., description="运势偏好")
    scope_avoid: str = Field(..., description="运势避免")
    scope_summary: str = Field(..., description="运势总结")
    sign_explains: List[SignExplainVo] = Field(default_factory=list, description="行星星座解释列表")


class SignInfoVo(BaseModel):
    tag: Optional[str] = None
    label: Optional[str] = None
    info: Optional[str] = None


class SignVo(BaseModel):
    id: int = Field(..., description="星座ID")
    name: str = Field(..., description="星座名称")
    en_name: str = Field(..., description="星座英文名称")
    attr: Optional[str] = None
    img_url: Optional[str] = None
    rec_img_url: Optional[str] = None
    circle_img_url: Optional[str] = None
    date: Optional[str] = None
    details: Optional[List[SignInfoVo]] = None


class SignCompatVo(BaseModel):
    from_sign_name: Optional[str] = None
    from_img_url: Optional[str] = None
    to_sign_name: Optional[str] = None
    to_img_url: Optional[str] = None
    score: int = Field(..., description="打分")
    comment: str = Field(..., description="评语")
    male_desc: str = Field(..., description="男-女描述")
    female_desc: str = Field(..., description="女-男描述")


# ----- Naks -----


class NaksInfo(BaseModel):
    idx: int = Field(..., description="星宿ID")
    name: str = Field(..., description="星宿名称")
    user_id: Optional[str] = None
    tip: str = Field("", description="星宿短标签")
    brief: str = Field("", description="星宿一句话简介")


class NaksSection(BaseModel):
    title: str = Field(..., description="段落标题")
    content: str = Field(..., description="段落内容")


class NaksRelationComments(BaseModel):
    description: str = Field(..., description="关系描述")
    comments: List[NaksSection] = Field(default_factory=list)


class NaksRelation(BaseModel):
    other_naks: NaksInfo = Field(..., description="目标星宿")
    relation_type: str = Field(..., description="关系类型")
    is_reverse: bool = Field(..., description="是否为反向关系")
    comments: Optional[NaksRelationComments] = None


class NaksVo(BaseModel):
    natal_naks_info: NaksInfo = Field(..., description="本命星宿信息")
    daily_naks_info: NaksInfo = Field(..., description="值日星宿信息")
    others_natal_relation: List[NaksRelation] = Field(default_factory=list)
    others_daily_relation: List[NaksRelation] = Field(default_factory=list)
    natal_interps: List[NaksSection] = Field(default_factory=list)
    daily_interps: List[NaksSection] = Field(default_factory=list)
    analysis_time: Optional[str] = None


