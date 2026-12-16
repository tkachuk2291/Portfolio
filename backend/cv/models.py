from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    tagline = models.CharField(max_length=255)
    status = models.CharField(max_length=120, blank=True)
    about = models.TextField(help_text="Paragraphs separated by a blank line. Wrap words in **double asterisks** to make them bold.")
    photo = models.CharField(max_length=255, default="avatar.jpg")
    telegram = models.URLField()
    email = models.EmailField()
    github = models.URLField()
    linkedin = models.URLField(blank=True)
    resume_url = models.URLField(blank=True)
    contact_title = models.CharField(max_length=160)
    contact_text = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Ordered(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        abstract = True
        ordering = ["order", "id"]


class Metric(Ordered):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="metrics")
    value = models.CharField(max_length=20)
    highlight = models.BooleanField(default=False)
    label = models.CharField(max_length=160)

    class Meta(Ordered.Meta):
        pass

    def __str__(self):
        return f"{self.value} {self.label}"


class Experience(Ordered):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="experience")
    period = models.CharField(max_length=60)
    role = models.CharField(max_length=120)
    company = models.CharField(max_length=120)
    summary = models.CharField(max_length=200, blank=True)
    highlights = models.TextField(help_text="One achievement per line. **Bold** is supported.")
    tech = models.CharField(max_length=255, blank=True, help_text="Comma-separated")

    class Meta(Ordered.Meta):
        verbose_name_plural = "experience"

    def __str__(self):
        return f"{self.role} · {self.company}"


class Product(Ordered):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="products")
    emoji = models.CharField(max_length=8)
    name = models.CharField(max_length=80)
    description = models.TextField()
    how_built = models.TextField(blank=True)
    tech = models.CharField(max_length=255, blank=True, help_text="Comma-separated")
    bot_username = models.CharField(max_length=64, blank=True)
    repo = models.CharField(max_length=100, blank=True, help_text="Repository name on the profile's GitHub")
    site = models.URLField(blank=True)
    is_live = models.BooleanField(default=True)

    class Meta(Ordered.Meta):
        pass

    def __str__(self):
        return self.name

    @property
    def bot_url(self):
        return f"https://t.me/{self.bot_username}" if self.bot_username else ""

    @property
    def repo_url(self):
        return f"{self.profile.github.rstrip('/')}/{self.repo}" if self.repo else ""


class Principle(Ordered):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="principles")
    icon = models.CharField(max_length=8)
    title = models.CharField(max_length=80)
    text = models.TextField()

    class Meta(Ordered.Meta):
        pass

    def __str__(self):
        return self.title
