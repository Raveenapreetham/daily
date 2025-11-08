class prof:
    def __init__(self,about,follow,past):
        self.about=about
        self.follow_count =follow
        self.past_count =past
    def pro(self):
        return f' My about is:{self.about}, My follow is:{self.follow_count}, My past count is:{self.past_count}'
