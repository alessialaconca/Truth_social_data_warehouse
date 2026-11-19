USE [Group_ID_14_DB];
GO

/* ============================================================
   VERSIONE PYTHON
   ============================================================ */

CREATE TABLE dbo.Users_python (
    UserId              INT             NOT NULL,
    UserCreationDate    DATE            NULL,
    Username            NVARCHAR(255)   NULL,
    FollowerCount       INT             NULL,
    FollowingCount      INT             NULL,
    ProfileUrl          NVARCHAR(2048)  NULL,

    PRIMARY KEY (UserId)
);
GO

CREATE TABLE dbo.EventDates_python (
    DateId          INT           NOT NULL, -- YYYYMMDD
    MonthId         INT           NOT NULL, -- YYYYMM
    EventDay        INT           NOT NULL,
    EventMonth      INT           NOT NULL,
    EventSeason     NVARCHAR(20)  NOT NULL,
    EventYear       INT           NOT NULL,

    PRIMARY KEY (DateId)
);
GO

CREATE TABLE dbo.Hashtags_python (
    HashtagId  INT             NOT NULL,
    Name       NVARCHAR(512)   NULL,
    FirstSeen  DATETIME2(0)    NULL,

    PRIMARY KEY (HashtagId)
);
GO

CREATE TABLE dbo.Media_python (
    MediaId   INT             NOT NULL,
    MediaUrl  NVARCHAR(2048)  NULL,
    MediaFormat  NVARCHAR(10)     NULL,

    PRIMARY KEY (MediaId)
);
GO

CREATE TABLE dbo.ExternalURLs_python (
    UrlId  INT             NOT NULL,
    UrlDomain   NVARCHAR(255)   NULL,
    ExternalUrl       NVARCHAR(2048)  NULL,

    PRIMARY KEY (UrlId)
);
GO

CREATE TABLE dbo.Truths_python (
    TruthId          INT          NOT NULL,
    IsRetruth        BIT             NOT NULL,
    IsReply          BIT             NOT NULL,
    UserId           INT             NOT NULL,
    LikeCount        INT          NULL,
    RetruthCount     INT          NULL,
    ReplyCount       INT          NULL,
    TruthText           NVARCHAR(MAX)   NULL,
    TruthUrl            NVARCHAR(2048)  NULL,
    TruthRetruthed   INT          NULL,
    PostDate         DATE            NULL,
    PostTime         TIME(0)         NULL,
    Category         NVARCHAR(100)   NOT NULL,

    PRIMARY KEY (TruthId),
    FOREIGN KEY (UserId) REFERENCES dbo.Users_python(UserId)
);
GO

CREATE TABLE dbo.Quotes_python (
    QuoteId    INT  IDENTITY(1,1) NOT NULL,
    QuotedId   INT     NOT NULL,
    QuotingId  INT     NOT NULL,
    TruthId    INT  NOT NULL,
    QuotedExternalId INT  NOT NULL,

    PRIMARY KEY (QuoteId),
    FOREIGN KEY (QuotedId) REFERENCES dbo.Users_python(UserId),
    FOREIGN KEY (QuotingId) REFERENCES dbo.Users_python(UserId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_python(TruthId)
);
GO

CREATE TABLE dbo.IsFollowed_python (
    FollowerId  INT  NOT NULL,
    FollowedId  INT  NOT NULL,

    PRIMARY KEY (FollowerId, FollowedId),
    FOREIGN KEY (FollowerId) REFERENCES dbo.Users_python(UserId),
    FOREIGN KEY (FollowedId) REFERENCES dbo.Users_python(UserId)
);
GO

CREATE TABLE dbo.TruthHashtag_python (
    HashtagId  INT     NOT NULL,
    TruthId    INT  NOT NULL,

    PRIMARY KEY (HashtagId, TruthId),
    FOREIGN KEY (HashtagId) REFERENCES dbo.Hashtags_python(HashtagId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_python(TruthId)
);
GO

CREATE TABLE dbo.TruthMedia_python (
    MediaId  INT     NOT NULL,
    TruthId  INT  NOT NULL,

    PRIMARY KEY (MediaId, TruthId),
    FOREIGN KEY (MediaId) REFERENCES dbo.Media_python(MediaId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_python(TruthId)
);
GO

CREATE TABLE dbo.TruthURLs_python (
    UrlId  INT     NOT NULL,
    TruthId     INT  NOT NULL,

    PRIMARY KEY (UrlId, TruthId),
    FOREIGN KEY (UrlId)
        REFERENCES dbo.ExternalURLs_python(UrlId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_python(TruthId)
);
GO

CREATE TABLE dbo.Events_python (
    EventId           INT                NOT NULL,
    UserId            INT                NOT NULL,
    TruthId           INT             NOT NULL,
    DateId            INT                NOT NULL,
    EventDateTimeET   TIME(0)  NOT NULL,
    Is_Daytime        BIT                NOT NULL,
    EventType         VARCHAR(3)         NOT NULL,

    PRIMARY KEY (EventId),
    FOREIGN KEY (UserId) REFERENCES dbo.Users_python(UserId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_python(TruthId),
    FOREIGN KEY (DateId) REFERENCES dbo.EventDates_python(DateId)
);
GO

/* ============================================================
   VERSIONE SSIS
   ============================================================ */

CREATE TABLE dbo.Users_IS (
    UserId              INT             NOT NULL,
    UserCreationDate    DATE            NULL,
    Username            NVARCHAR(255)   NULL,
    FollowerCount       INT             NULL,
    FollowingCount      INT             NULL,
    ProfileUrl          NVARCHAR(2048)  NULL,

    PRIMARY KEY (UserId)
);
GO

CREATE TABLE dbo.EventDates_IS (
    DateId          INT           NOT NULL, -- YYYYMMDD
    MonthId         INT           NOT NULL, -- YYYYMM
    EventDay        INT           NOT NULL,
    EventMonth      INT           NOT NULL,
    EventSeason     NVARCHAR(20)  NOT NULL,
    EventYear       INT           NOT NULL,

    PRIMARY KEY (DateId)
);
GO

CREATE TABLE dbo.Hashtags_IS (
    HashtagId  INT             NOT NULL,
    Name       NVARCHAR(512)   NULL,
    FirstSeen  DATETIME2(0)    NULL,

    PRIMARY KEY (HashtagId)
);
GO

CREATE TABLE dbo.Media_IS (
    MediaId   INT             NOT NULL,
    MediaUrl  NVARCHAR(2048)  NULL,
    MediaFormat  NVARCHAR(10)     NULL,

    PRIMARY KEY (MediaId)
);
GO

CREATE TABLE dbo.ExternalURLs_IS (
    UrlId  INT             NOT NULL,
    UrlDomain   NVARCHAR(255)   NULL,
    ExternalUrl       NVARCHAR(2048)  NULL,

    PRIMARY KEY (UrlId)
);
GO

CREATE TABLE dbo.Truths_IS (
    TruthId          INT          NOT NULL,
    IsRetruth        BIT             NOT NULL,
    IsReply          BIT             NOT NULL,
    UserId           INT             NOT NULL,
    LikeCount        INT          NULL,
    RetruthCount     INT          NULL,
    ReplyCount       INT          NULL,
    TruthText           NVARCHAR(MAX)   NULL,
    TruthUrl            NVARCHAR(2048)  NULL,
    TruthRetruthed   INT          NULL,
    PostDate         DATE            NULL,
    PostTime         TIME(0)         NULL,
    Category         NVARCHAR(100)   NOT NULL,

    PRIMARY KEY (TruthId),
    FOREIGN KEY (UserId) REFERENCES dbo.Users_IS(UserId)
);
GO

CREATE TABLE dbo.Quotes_IS (
    QuoteId    INT  IDENTITY(1,1) NOT NULL,
    QuotedId   INT     NOT NULL,
    QuotingId  INT     NOT NULL,
    TruthId    INT  NOT NULL,
    QuotedExternalId INT  NOT NULL,

    PRIMARY KEY (QuoteId),
    FOREIGN KEY (QuotedId) REFERENCES dbo.Users_IS(UserId),
    FOREIGN KEY (QuotingId) REFERENCES dbo.Users_IS(UserId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_IS(TruthId)
);
GO

CREATE TABLE dbo.IsFollowed_IS (
    FollowerId  INT  NOT NULL,
    FollowedId  INT  NOT NULL,

    PRIMARY KEY (FollowerId, FollowedId),
    FOREIGN KEY (FollowerId) REFERENCES dbo.Users_IS(UserId),
    FOREIGN KEY (FollowedId) REFERENCES dbo.Users_IS(UserId)
);
GO

CREATE TABLE dbo.TruthHashtag_IS (
    HashtagId  INT     NOT NULL,
    TruthId    INT  NOT NULL,

    PRIMARY KEY (HashtagId, TruthId),
    FOREIGN KEY (HashtagId) REFERENCES dbo.Hashtags_IS(HashtagId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_IS(TruthId)
);
GO

CREATE TABLE dbo.TruthMedia_IS (
    MediaId  INT     NOT NULL,
    TruthId  INT  NOT NULL,

    PRIMARY KEY (MediaId, TruthId),
    FOREIGN KEY (MediaId) REFERENCES dbo.Media_IS(MediaId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_IS(TruthId)
);
GO

CREATE TABLE dbo.TruthURLs_IS (
    UrlId  INT     NOT NULL,
    TruthId     INT  NOT NULL,

    PRIMARY KEY (UrlId, TruthId),
    FOREIGN KEY (UrlId)
        REFERENCES dbo.ExternalURLs_IS(UrlId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_IS(TruthId)
);
GO

CREATE TABLE dbo.Events_IS (
    EventId           INT                NOT NULL,
    UserId            INT                NOT NULL,
    TruthId           INT             NOT NULL,
    DateId            INT                NOT NULL,
    EventDateTimeET   TIME(0)  NOT NULL,
    Is_Daytime        BIT                NOT NULL,
    EventType         VARCHAR(3)         NOT NULL,

    PRIMARY KEY (EventId),
    FOREIGN KEY (UserId) REFERENCES dbo.Users_IS(UserId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_IS(TruthId),
    FOREIGN KEY (DateId) REFERENCES dbo.EventDates_IS(DateId)
);
GO

ALTER TABLE dbo.Quotes_python ALTER COLUMN QuotedExternalId BIGINT NOT NULL;
ALTER TABLE dbo.Quotes_IS ALTER COLUMN QuotedExternalId BIGINT NOT NULL;
GO

# dummy user
INSERT INTO dbo.Users_python (UserId, UserCreationDate, Username, FollowerCount, FollowingCount, ProfileUrl)
VALUES (-1, NULL, NULL, NULL, NULL, NULL);
GO