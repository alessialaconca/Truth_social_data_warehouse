USE [Group_ID_14_DB];
GO

/* Python*/

CREATE TABLE dbo.Users_python (
    UserId              INT             NOT NULL,
    Username            NVARCHAR(255)   NULL,
    FollowerCount       INT             NULL,

    PRIMARY KEY (UserId)
);
GO

CREATE TABLE dbo.EventDates_python (
    DateId          INT           NOT NULL,
    MonthId         INT           NULL,
    EventDay        TINYINT           NULL,
    EventMonth      TINYINT           NULL,
    EventSeason     NVARCHAR(20)  NULL,
    EventYear       SMALLINT           NULL,

    PRIMARY KEY (DateId)
);
GO

CREATE TABLE dbo.Hashtags_python (
    HashtagId       INT            NOT NULL,
    HashtagName       NVARCHAR(512)   NULL,
    FirstSeen  INT    NULL,

    PRIMARY KEY (HashtagId)
);
GO

CREATE TABLE dbo.Media_python (
    MediaId      INT             NOT NULL,
    MediaFormat  NVARCHAR(10)    NULL,
    MediaSize    FLOAT        NULL,

    PRIMARY KEY (MediaId)
);
GO


CREATE TABLE dbo.Truths_python (
    TruthId          BIGINT          NOT NULL,
    IsRetruth        BIT             NULL,
    IsReply          BIT             NULL,
    LikeCount        INT             NULL,
    RetruthCount     INT             NULL,
    ReplyCount       INT             NULL,
    OriginalTruth    BIGINT          NULL,
    TruthRetruthed   BIGINT          NULL,
    Category         NVARCHAR(100)   NULL,

    PRIMARY KEY (TruthId)
);
GO


CREATE TABLE dbo.TruthHashtag_python (
    HashtagId  INT     NOT NULL,
    TruthId    BIGINT  NOT NULL,

    PRIMARY KEY (HashtagId, TruthId),
    FOREIGN KEY (HashtagId) REFERENCES dbo.Hashtags_python(HashtagId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_python(TruthId)
);
GO

CREATE TABLE dbo.TruthMedia_python (
    MediaId  INT     NOT NULL,
    TruthId  BIGINT  NOT NULL,

    PRIMARY KEY (MediaId, TruthId),
    FOREIGN KEY (MediaId) REFERENCES dbo.Media_python(MediaId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_python(TruthId)
);
GO

CREATE TABLE dbo.Events_python (
    EventId           INT         NOT NULL,
    UserId            INT         NOT NULL,
    AuthorId          INT         NOT NULL,
    TruthId           BIGINT      NOT NULL,
    DateId            INT         NOT NULL,
    EventDateTimeET   INT         NULL,
    EventType         VARCHAR(3)  NULL,

    PRIMARY KEY (EventId),
    FOREIGN KEY (UserId) REFERENCES dbo.Users_python(UserId),
    FOREIGN KEY (AuthorId) REFERENCES dbo.Users_python(UserId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_python(TruthId),
    FOREIGN KEY (DateId) REFERENCES dbo.EventDates_python(DateId)
);
GO

/* SSIS*/

CREATE TABLE dbo.Users_IS (
    UserId              INT             NOT NULL,
    Username            NVARCHAR(255)   NULL,
    FollowerCount       INT             NULL,

    PRIMARY KEY (UserId)
);
GO

CREATE TABLE dbo.EventDates_IS (
    DateId          INT           NOT NULL,
    MonthId         INT           NULL,
    EventDay        TINYINT           NULL,
    EventMonth      TINYINT           NULL,
    EventSeason     NVARCHAR(20)  NULL,
    EventYear       SMALLINT           NULL,

    PRIMARY KEY (DateId)
);
GO

CREATE TABLE dbo.Hashtags_IS (
    HashtagId       INT            NOT NULL,
    HashtagName       NVARCHAR(512)   NULL,
    FirstSeen  INT    NULL,

    PRIMARY KEY (HashtagId)
);
GO

CREATE TABLE dbo.Media_IS (
    MediaId      INT             NOT NULL,
    MediaFormat  NVARCHAR(10)    NULL,
    MediaSize    FLOAT        NULL,

    PRIMARY KEY (MediaId)
);
GO


CREATE TABLE dbo.Truths_IS (
    TruthId          BIGINT          NOT NULL,
    IsRetruth        BIT             NULL,
    IsReply          BIT             NULL,
    LikeCount        INT             NULL,
    RetruthCount     INT             NULL,
    ReplyCount       INT             NULL,
    OriginalTruth    BIGINT          NULL,
    TruthRetruthed   BIGINT          NULL,
    Category         NVARCHAR(100)   NULL,

    PRIMARY KEY (TruthId)
);
GO


CREATE TABLE dbo.TruthHashtag_IS (
    HashtagId  INT     NOT NULL,
    TruthId    BIGINT  NOT NULL,

    PRIMARY KEY (HashtagId, TruthId),
    FOREIGN KEY (HashtagId) REFERENCES dbo.Hashtags_IS(HashtagId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_IS(TruthId)
);
GO

CREATE TABLE dbo.TruthMedia_IS (
    MediaId  INT     NOT NULL,
    TruthId  BIGINT  NOT NULL,

    PRIMARY KEY (MediaId, TruthId),
    FOREIGN KEY (MediaId) REFERENCES dbo.Media_IS(MediaId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_IS(TruthId)
);
GO

CREATE TABLE dbo.Events_IS (
    EventId           INT         NOT NULL,
    UserId            INT         NOT NULL,
    AuthorId          INT         NOT NULL,
    TruthId           BIGINT      NOT NULL,
    DateId            INT         NOT NULL,
    EventDateTimeET   INT         NULL,
    EventType         VARCHAR(3)  NULL,

    PRIMARY KEY (EventId),
    FOREIGN KEY (UserId) REFERENCES dbo.Users_IS(UserId),
    FOREIGN KEY (AuthorId) REFERENCES dbo.Users_IS(UserId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_IS(TruthId),
    FOREIGN KEY (DateId) REFERENCES dbo.EventDates_IS(DateId)
);
GO

/* Dummy User */

INSERT INTO dbo.Users_python (UserId, Username, FollowerCount)
VALUES (-1, NULL, NULL);

INSERT INTO dbo.Users_IS (UserId, Username, FollowerCount)
VALUES (-1, NULL, NULL);
GO