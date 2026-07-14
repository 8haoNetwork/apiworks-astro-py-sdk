"""奇门遁甲 / 大六壬 response VOs."""
from __future__ import annotations

from typing import Dict, List, Literal, Optional

from pydantic import BaseModel, Field

# ----- Shared calendar bits -----


class QimenJieQiItemVo(BaseModel):
    name: str = Field(..., description="节气名")
    jiaojie_local: str = Field(..., description="交节本地时间")


class QimenPillarVo(BaseModel):
    label: str = Field(..., description="干支与单位，如丙午年")
    kong_wang: str = Field(..., description="旬空两地支连写")


class QimenPaiFaVo(BaseModel):
    digest: str = Field(..., description="一行排法摘要")
    qiju_type: str = Field(..., description="起局类型中文")
    ju_method: Optional[str] = None
    pai_method: str = Field(..., description="排盘方式中文")
    ju_lineage: Optional[str] = None


# ----- Qimen nested -----


class QimenGeJuVo(BaseModel):
    name: str = Field(..., description="格局名")
    level: str = Field(..., description="吉凶层级 key")
    level_cn: str = Field(..., description="吉凶中文")
    title: str = Field(..., description="展示标题")
    summary: str = Field(..., description="一句话摘要")
    tags: List[str] = Field(default_factory=list)
    scenarios: List[str] = Field(default_factory=list)
    desc: str = ""
    tian_gan: str = ""
    di_gan: str = ""
    door_hint: Optional[str] = None
    pattern_type: str = Field("qiyi", description="qiyi | star_door")
    shen_xing: Optional[str] = None
    ba_men: Optional[str] = None


class QimenPalaceMarkerVo(BaseModel):
    code: str = Field(..., description="kong_wang | yi_ma | …")
    name: str = Field(..., description="展示名")
    brief: Optional[str] = None


class QimenGanStateVo(BaseModel):
    changsheng: Optional[str] = None
    wang_shuai: Optional[str] = None


class QimenGanAuxVo(BaseModel):
    tian: Optional[QimenGanStateVo] = None
    di: Optional[QimenGanStateVo] = None


class QimenPalaceAuxVo(BaseModel):
    gan: Optional[QimenGanAuxVo] = None


class QimenYingQiVo(BaseModel):
    houtian: int = Field(..., description="后天数")
    xiantian: Optional[int] = None
    wuxing: List[int] = Field(default_factory=list)
    pool: List[int] = Field(default_factory=list)


class JiuGongCellVo(BaseModel):
    luoshu: int = Field(..., ge=1, le=9)
    bagua: str = Field(..., description="卦名")
    gong: str = Field(..., description="宫标识")
    wuxing: str = Field(..., description="宫位五行")
    di_pan_gan: Optional[List[str]] = None
    tian_pan_gan: Optional[List[str]] = None
    an_gan: Optional[str] = None
    an_gan_layers: Optional[List[str]] = None
    shen_trail: Optional[str] = None
    men_trail: Optional[str] = None
    jiu_xing: Optional[str] = None
    ba_men: Optional[str] = None
    ba_shen: Optional[str] = None
    ge_ju: Optional[QimenGeJuVo] = None
    markers: List[QimenPalaceMarkerVo] = Field(default_factory=list)
    palace_aux: Optional[QimenPalaceAuxVo] = None
    ying_qi: Optional[QimenYingQiVo] = None
    nei_wai: Optional[str] = None
    shen_xing: Optional[str] = None
    ju: Optional[str] = None


class QimenShanXiangVo(BaseModel):
    shan_mount: str = Field(..., description="坐山英文 code")
    xiang_mount: str = Field(..., description="向山英文 code")
    yuan: Literal["shang", "zhong", "xia"] = Field(...)
    yuan_label: str = Field(..., description="上元/中元/下元")
    event_year: int = Field(..., description="用事年")
    equivalent_day: str = Field(..., description="等效日柱")
    equivalent_hour: str = Field(..., description="等效时柱")


class QimenHuangHeiDaoHourVo(BaseModel):
    hour_branch: str
    hour_label: str
    god_code: str
    god_name: str
    dao_type: Literal["huang", "hei"]
    auspicious: bool
    brief: Optional[str] = None


class QimenSpecialPatternVo(BaseModel):
    code: str
    name: str
    category: str
    brief: Optional[str] = None


class LiurenKeBrief(BaseModel):
    """奇门穿壬附带的六壬四课简版。"""
    name: str
    tian: str
    di: str


class LiurenChuanBrief(BaseModel):
    name: str
    gan_zhi: str
    shen: str


class LiurenInfoVo(BaseModel):
    """奇门穿壬附带的六壬简数据。"""
    input_time: str
    true_solar_time: Optional[str] = None
    lunar: str
    type: str
    day_gan_zhi: str
    yue_jiang: str
    shi: str
    tian_pan: Dict[str, str]
    di_pan: Dict[str, str]
    si_ke: List[LiurenKeBrief] = Field(default_factory=list)
    san_chuan: List[LiurenChuanBrief] = Field(default_factory=list)
    tian_jiang: Dict[str, str] = Field(default_factory=dict)


class QimenResultVo(BaseModel):
    """奇门排盘统一响应。"""
    input_time: str
    true_solar_time: Optional[str] = None
    lunar: str
    weekday_cn: Optional[str] = None
    pai_fa: QimenPaiFaVo
    type: str
    ju_method: Optional[str] = None
    pai_method: str
    jie_qi_prev: QimenJieQiItemVo
    jie_qi_next: QimenJieQiItemVo
    year_pillar: QimenPillarVo
    month_pillar: QimenPillarVo
    day_pillar: QimenPillarVo
    gender: Optional[str] = None
    location: Optional[str] = None
    nian_ming: Optional[str] = None
    liuren_data: Optional[Dict[str, LiurenInfoVo]] = None
    year_gan_zhi: str
    month_gan_zhi: str
    day_gan_zhi: str
    pan_variant: str = Field(..., description="shijia_chaibu | rijia_jinhan | shanxiang | …")
    shan_xiang: Optional[QimenShanXiangVo] = None
    yin_yang: Literal["yang", "yin"]
    ju_display: str
    solar_term: str
    ding_ju_term: Optional[str] = None
    ju_num: Optional[int] = None
    yuan: Optional[str] = None
    hour_pillar: Optional[QimenPillarVo] = None
    xun_shou: Optional[str] = None
    zhi_fu: Optional[str] = None
    zhi_shi: Optional[str] = None
    tian_yi: Optional[str] = None
    special_patterns: List[QimenSpecialPatternVo] = Field(default_factory=list)
    jiu_gong: Dict[str, JiuGongCellVo]
    huang_hei_dao: Optional[List[QimenHuangHeiDaoHourVo]] = None
    shi_gan_zhi: Optional[str] = None


# ----- Liuren -----


class LiurenInterpretVo(BaseModel):
    category: str
    name: str
    title: str
    summary: str
    tags: List[str] = Field(default_factory=list)
    scenarios: List[str] = Field(default_factory=list)
    desc: str = ""
    level: Optional[str] = None
    level_cn: Optional[str] = None
    meta_lines: List[str] = Field(default_factory=list)


class LiurenGeJuItemVo(BaseModel):
    name: str
    interpret: Optional[LiurenInterpretVo] = None


class LiurenPalaceNoteVo(BaseModel):
    earth: str
    sky: str
    tian_jiang: str
    is_shi: bool = False
    is_di_fen: bool = False
    interpret: Optional[LiurenInterpretVo] = None


class LiurenKeVo(BaseModel):
    name: str
    tian: str
    di: Optional[str] = None
    tian_jiang: str = ""
    wu_xing: Optional[str] = None
    yin_yang: Optional[str] = None
    wang_shuai: Optional[str] = None
    is_yong_shen: Optional[bool] = None
    na_yin: Optional[str] = None
    interpret: Optional[LiurenInterpretVo] = None


class LiurenChuanVo(BaseModel):
    name: str
    zhi: str
    gan_zhi: str
    tian_jiang: str
    liu_qin: str
    kong_wang: Optional[str] = None
    shen: str
    interpret: Optional[LiurenInterpretVo] = None


class LiurenResultVo(BaseModel):
    """大六壬 / 金口诀排盘完整结果。"""
    input_time: str
    true_solar_time: Optional[str] = None
    lunar: str
    weekday_cn: Optional[str] = None
    type: str
    gui_method: str
    di_fen: Optional[str] = None
    solar_term: str
    jie_qi_prev: QimenJieQiItemVo
    jie_qi_next: QimenJieQiItemVo
    year_pillar: QimenPillarVo
    month_pillar: QimenPillarVo
    day_pillar: QimenPillarVo
    hour_pillar: QimenPillarVo
    year_gan_zhi: str
    month_gan_zhi: str
    day_gan_zhi: str
    shi_gan_zhi: str
    yue_jiang: str
    yue_jiang_name: str
    shi: str
    ge_ju: List[str] = Field(default_factory=list)
    ge_ju_detail: List[LiurenGeJuItemVo] = Field(default_factory=list)
    ri_ma: Optional[str] = None
    tian_pan: Dict[str, str]
    di_pan: Dict[str, str]
    tian_jiang: Dict[str, str]
    tian_jiang_on_earth: Dict[str, str]
    palace_notes: Dict[str, LiurenPalaceNoteVo] = Field(default_factory=dict)
    si_ke: List[LiurenKeVo] = Field(default_factory=list)
    san_chuan: List[LiurenChuanVo] = Field(default_factory=list)
