from typing import List


class Horse:
    def __init__(
        self,
        name,
        wakuban,
        umaban,
        hyouka,
        sp_nouryokuchi,
        senkouryoku,
        sp_shinrai,
        sp_chousei,
        sp_saidai,
        sueashiryoku,
    ):
        self.name = name
        self.wakuban = wakuban
        self.umaban = umaban
        self.hyouka = hyouka
        self.sp_nouryokuchi = sp_nouryokuchi
        self.senkouryoku = senkouryoku
        self.sp_shinrai = sp_shinrai
        self.sp_chousei = sp_chousei
        self.sp_saidai = sp_saidai
        self.sueashiryoku = sueashiryoku

    def __repr__(self):
        return f"{self.wakuban} {self.umaban} {self.hyouka} {self.name} {self.sp_nouryokuchi} {self.senkouryoku} {self.sp_shinrai} {self.sp_chousei} {self.sp_saidai} {self.sueashiryoku}"


class Race:
    def __init__(self, horses: List[Horse] = list()):
        self.horses = horses

    def predict_corners(self):
        # TODO: 先行力と枠番から並びを予測する
        ...
