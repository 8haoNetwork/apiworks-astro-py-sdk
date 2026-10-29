"""Request models for ApiWorks API. Match server DTOs for easy JSON body."""
from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, Field

from .common import TimeAndLocation

# Supported app locales: zh-Hans (default) | zh-Hant | en
DEFAULT_LANG = "zh-Hans"


# ----- Chart: base options (simplified, server accepts more) -----

class ChartBaseQry(BaseModel):
    """Base chart options. All optional with server defaults."""
    lang: str = Field(
        default=DEFAULT_LANG,
        description="语言：zh-Hans（简体，默认）| zh-Hant（繁体）| en",
    )
    bodies: list[str] = Field(
        default_factory=lambda: ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "m"],
        description="Planet body codes",
    )
    asteroids: list[str] = Field(default_factory=list, description="Asteroid codes")
    virtual_bodies: list[str] = Field(default_factory=lambda: ["11"], description="Virtual body codes")
    zodiac: str = Field(default="tropical", description="tropical | sidereal")
    calc_method: str = Field(default="modern", description="modern | classical")
    house_system: Optional[str] = Field(default=None, description="P, K, W, etc.")
    render_mode: str = Field(default="default", description="default | pro | no_display")
    include_corpus: bool = Field(default=True, description="Include corpus")
    planet_orbs: Optional[dict[str, float]] = None
    aspect_orbs: Optional[dict[str, float]] = None


class SinglePointQry(TimeAndLocation, ChartBaseQry):
    """Single-point chart (natal, current sky)."""
    pass


class DoublePointQry(ChartBaseQry):
    """Two-point chart (transit, comparison, composite, etc.)."""
    user_list: list[TimeAndLocation] = Field(
        ...,
        description="Two time-location points",
        min_length=2,
        max_length=2,
    )


class SpTransitDateQry(TimeAndLocation, ChartBaseQry):
    """Single point + transit date (triple limit, secondary, firdaria, etc.)."""
    transit_dt: str = Field(..., description="Transit datetime, format: 1999-10-17 21:00:00")


class DpTransitDateQry(ChartBaseQry):
    """Two points + transit date (compose triple/sec limit, marks triple/sec, etc.)."""
    user_list: list[TimeAndLocation] = Field(..., min_length=2, max_length=2)
    transit_dt: str = Field(..., description="Transit datetime")


# ----- Sign -----

class SignQry(TimeAndLocation):
    """My-sign query (birth point + lang)."""
    lang: str = Field(
        default=DEFAULT_LANG,
        description="语言：zh-Hans | zh-Hant | en，默认 zh-Hans",
    )


# ----- Scope -----

class ScopeQryReq(BaseModel):
    """Scope query (day/week/month/year) and event/transit."""
    lang: str = Field(
        default=DEFAULT_LANG,
        description="语言：zh-Hans | zh-Hant | en，默认 zh-Hans",
    )
    birth_point: TimeAndLocation = Field(..., description="Birth time and location")
    transit_point: TimeAndLocation = Field(..., description="Transit time and location")


# ----- Ziwei -----

class ZiweiNatalQry(BaseModel):
    """Ziwei natal chart request."""
    lang: str = Field(
        default=DEFAULT_LANG,
        description="语言：zh-Hans | zh-Hant，默认 zh-Hans",
    )
    birth_dt: str = Field(..., description="Birth datetime, format: 1999-10-17 21:00:00")
    tz: int = Field(8, description="Timezone")
    gender: str = Field(..., description="male | female")
    longitude: Optional[float] = Field(116.39, description="Longitude")
    latitude: Optional[float] = Field(39.91, description="Latitude")
    is_solar_time: bool = Field(False, description="Use solar time")
    is_late_zi: bool = Field(False, description="Late zi hour handling")
    leap_boundary: Optional[str] = Field("mid_month", description="mid_month | current_month | next_month")
    custom_transforms: Optional[dict[str, Any]] = None


class ZiweiQry(ZiweiNatalQry):
    """Ziwei chart with target date (for limits)."""
    target_dt: Optional[str] = Field(None, description="Target datetime for limits")


# ----- Naks -----

class NaksBirthInfo(BaseModel):
    """Birth info for Naks relation."""
    birth_dt: str = Field(..., description="Birth datetime")
    tz: int = Field(8, description="Timezone")
    longitude: Optional[float] = None
    latitude: Optional[float] = None
    user_id: Optional[str] = Field("", description="User id for response")


class NaksQry(BaseModel):
    """Naks relations query."""
    lang: str = Field(
        default=DEFAULT_LANG,
        description="语言：zh-Hans | zh-Hant，默认 zh-Hans",
    )
    birth_info: NaksBirthInfo = Field(..., description="User birth info")
    others_birth_info: list[NaksBirthInfo] = Field(default_factory=list, description="Others' birth info")
    is_solar_time: bool = False
    is_late_zi: bool = False
    niu_xiu_handle: str = Field("nvxiu", description="nvxiu | douxiu")


# ----- Bazi -----

class BaziNatalQry(BaseModel):
    """Bazi natal request."""
    lang: str = Field(
        default=DEFAULT_LANG,
        description="语言：zh-Hans | zh-Hant，默认 zh-Hans",
    )
    birth_dt: str = Field(..., description="Birth datetime")
    tz: int = Field(8, description="Timezone")
    gender: str = Field(..., description="male | female")
    longitude: Optional[float] = Field(116.39, description="Longitude")
    latitude: Optional[float] = Field(39.91, description="Latitude")
    is_solar_time: bool = False
    is_late_zi: bool = False
    ming_shen_gong_month_rule: str = Field(
        "solar_term",
        description="命身宫月支起算：solar_term（默认）| zhongqi",
    )


class BaziFlowQry(BaziNatalQry):
    """Bazi flow (with target date)."""
    target_dt: Optional[str] = None


class BaziMatchQry(BaziNatalQry):
    """Bazi match (two persons)."""
    other_birth_dt: str = Field(..., description="Other's birth datetime")
    other_tz: int = Field(8, description="Other's timezone")
    other_dst_auto: bool = Field(True, description="Other's auto DST (China)")
    other_gender: str = Field(..., description="Other's gender: male | female")
    other_longitude: float = Field(116.39, description="Other's longitude")
    other_latitude: float = Field(39.91, description="Other's latitude")


# ----- Sanshi: Qimen / Liuren -----

class SanshiCalendarQry(BaseModel):
    """Shared calendar fields for Qimen / Liuren."""
    lang: str = Field(
        default=DEFAULT_LANG,
        description="语言：zh-Hans | zh-Hant，默认 zh-Hans",
    )
    qry_dt: Optional[str] = Field(None, description="Query datetime, format: 1999-10-17 21:00:00")
    tz: Optional[int] = Field(8, description="Timezone")
    dst_auto: bool = Field(True, description="Auto DST (China)")
    longitude: Optional[float] = Field(120.0, description="Longitude for solar time")
    latitude: Optional[float] = Field(None, description="Latitude for solar time")
    is_solar_time: bool = Field(False, description="Use true solar time")


class QimenQry(SanshiCalendarQry):
    """
    奇门遁甲排盘请求。

    type: shijia（时家，默认）| rijia（日家）| shanxiang（山向）
    pai_method: zhuanpan | feipan
    ju_method: 时家 chaibu/zhirun/maoshan/yinpan；日家 jinhan/traditional；山向 not_applicable
    """
    type: str = Field("shijia", description="shijia | rijia | shanxiang")
    pai_method: str = Field("zhuanpan", description="zhuanpan | feipan")
    feipan_style: str = Field(
        "zhigui",
        description="飞盘子流派（仅 feipan）：zhigui | yinpan | faqiao | mingfa | kuonang",
    )
    ju_method: Optional[str] = Field(
        None,
        description="定局方法，省略时按 type 默认",
    )
    with_liuren: Optional[bool] = Field(False, description="奇门穿壬（附六壬简数据）")
    shan: Optional[str] = Field(None, description="兼容：坐山十二支拼音，如 zi")
    shan_mount: Optional[str] = Field(None, description="坐山二十四山英文 code，如 gui")
    yuan: Optional[str] = Field(None, description="三元：shang | zhong | xia")
    tianqin_ji: Optional[str] = Field(
        None,
        description="天禽寄宫（山向+转盘）：kun2 | gen8 | seasonal",
    )


class LiurenQry(SanshiCalendarQry):
    """
    大六壬 / 金口诀排盘请求。

    type: daliuren（默认）| jinkoujue
    gui_method: tian（天贵，默认）| di（地贵）
    """
    type: str = Field("daliuren", description="daliuren | jinkoujue")
    di_fen: Optional[str] = Field(None, description="金口诀地分：zi…hai")
    gui_method: str = Field("tian", description="tian | di")


# ----- Report -----

class RomanticCreateQry(BaseModel):
    """Romantic (peach blossom) report."""
    user_birth_point: TimeAndLocation = Field(..., description="User birth point")
    user_current_point: TimeAndLocation = Field(..., description="User current point")
    user_id: str = Field(..., description="User id for idempotency")


class TogetherCreateQry(BaseModel):
    """Together (synastry) report."""
    user_birth_point: TimeAndLocation = Field(..., description="User birth point")
    other_birth_point: TimeAndLocation = Field(..., description="Other birth point")
    user_id: str = Field(..., description="User id for idempotency")


class WeeklyScopeCreateQry(BaseModel):
    """Weekly scope report."""
    user_birth_point: TimeAndLocation = Field(..., description="User birth point")
    transit_dt: str = Field(..., description="Transit datetime for the week")
    user_id: str = Field(..., description="User id for idempotency")


class YearlyScopeCreateQry(BaseModel):
    """Yearly scope report."""
    user_birth_point: TimeAndLocation = Field(..., description="User birth point")
    transit_dt: str = Field(..., description="Transit datetime (year used)")
    user_id: str = Field(..., description="User id for idempotency")


class WealthCreateQry(BaseModel):
    """Wealth report."""
    user_birth_point: TimeAndLocation = Field(..., description="User birth point")
    user_id: str = Field(..., description="User id for idempotency")


# ----- Qizheng (七政四余 / 政余) -----

class QizhengPersonQry(BaseModel):
    """比较盘一方生辰。"""
    birth_dt: str = Field(..., description="Birth datetime")
    tz: int = Field(8, description="Timezone")
    gender: str = Field(..., description="male | female")
    longitude: Optional[float] = Field(116.39, description="Longitude")
    latitude: Optional[float] = Field(39.91, description="Latitude")
    dst_auto: bool = Field(True, description="Auto DST (China)")
    is_solar_time: bool = False
    is_late_zi: bool = False


class QizhengNatalQry(BaseModel):
    """七政四余本命盘请求。"""
    lang: str = Field(
        default=DEFAULT_LANG,
        description="语言：zh-Hans | zh-Hant，默认 zh-Hans",
    )
    birth_dt: str = Field(..., description="Birth datetime")
    tz: int = Field(8, description="Timezone")
    gender: str = Field(..., description="male | female")
    longitude: Optional[float] = Field(116.39, description="Longitude")
    latitude: Optional[float] = Field(39.91, description="Latitude")
    dst_auto: bool = Field(True, description="Auto DST (China)")
    is_solar_time: bool = False
    is_late_zi: bool = False
    zodiac: str = Field("tropical", description="tropical | sidereal")
    xiu_ruler: str = Field("modern", description="modern（今宿）| ancient（古宿）")


class QizhengQry(QizhengNatalQry):
    """七政四余排盘（本命 + 行运）。"""
    target_dt: Optional[str] = Field(
        None,
        description="行运参照时刻；不传则当天 12:00:00",
    )


class QizhengComparisonQry(BaseModel):
    """七政四余比较盘；user_list 长度必须为 2：[0]=A，[1]=B。"""
    lang: str = Field(
        default=DEFAULT_LANG,
        description="语言：zh-Hans | zh-Hant，默认 zh-Hans",
    )
    user_list: list[QizhengPersonQry] = Field(..., min_length=2, max_length=2)
    zodiac: str = Field("tropical", description="tropical | sidereal")
    xiu_ruler: str = Field("modern", description="modern | ancient")
