QCHAT_NICKNAME_MINLENGTH: int = 3
QCHAT_NICKNAME_MAXLENGTH_DEFAULT: int = 32
ADMIN_MESSAGES_NICKNAME: str = "admin"
ADMIN_MESSAGES_AVATAR: str = "mIconWarning.svg"
ERROR_MESSAGES_COLOR: str = "#ff0000"
QCHAT_USER_AVATARS: dict[str, str] = {
    "Arrow Up": "mActionArrowUp.svg",
    "CAD": "cadtools/cad.svg",
    "Calculate": "mActionCalculateField.svg",
    "Camera": "mIconCamera.svg",
    "Certificate": "mIconCertificate.svg",
    "Comment": "mIconInfo.svg",
    "Compressed": "mIconZip.svg",
    "Folder": "mIconFolder.svg",
    "GeoPackage": "mGeoPackage.svg",
    "GPU": "mIconGPU.svg",
    "HTML": "mActionAddHtml.svg",
    "Information": "mActionPropertiesWidget.svg",
    "Network Logger": "mIconNetworkLogger.svg",
    "Postgis": "mIconPostgis.svg",
    "Python": "mIconPythonFile.svg",
    "Pyramid": "mIconPyramid.svg",
    "Raster": "mIconRaster.svg",
    "Spatialite": "mIconSpatialite.svg",
    "Tooltip": "mActionMapTips.svg",
    "XYZ": "mIconXyz.svg",
}

# QChat cheatcodes
CHEATCODE_IAMAROBOT: str = "iamarobot"
CHEATCODE_10OCLOCK: str = "its10oclock"
CHEATCODE_BOBLEBRICOLEUR: str = "boblebricoleur"
CHEATCODE_QGIS_PRO_LICENSE: str = "qgisprolicense"
CHEATCODE_DIZZY: str = "givemesomecheese"
CHEATCODE_FLICK: str = "lookattheflickofqgis"
CHEATCODE_VORTEX: str = "spaceandtime"
CHEATCODE_LOOPING: str = "eagleoftheroad"
CHEATCODE_WIZZ: str = "wizz"
CHEATCODE_GEOTRIGPT: str = "vAIsectomy"
CHEATCODE_NOTOKENS: str = "jeanclaude"
CHEATCODE_GALETTE_SAUCISSE: str = "galette-saucisse"
CHEATCODE_3CROCODILES: str = "3crocodiles"

CHEATCODES = [
    CHEATCODE_IAMAROBOT,
    CHEATCODE_10OCLOCK,
    CHEATCODE_BOBLEBRICOLEUR,
    CHEATCODE_QGIS_PRO_LICENSE,
    CHEATCODE_DIZZY,
    CHEATCODE_FLICK,
    CHEATCODE_VORTEX,
    CHEATCODE_LOOPING,
    CHEATCODE_WIZZ,
    CHEATCODE_GEOTRIGPT,
    CHEATCODE_NOTOKENS,
    CHEATCODE_GALETTE_SAUCISSE,
    CHEATCODE_3CROCODILES,
]

# QChat message types
QCHAT_MESSAGE_TYPE_UNCOMPLIANT = "uncompliant"
QCHAT_MESSAGE_TYPE_TEXT = "text"
QCHAT_MESSAGE_TYPE_IMAGE = "image"
QCHAT_MESSAGE_TYPE_NB_USERS = "nb_users"
QCHAT_MESSAGE_TYPE_NEWCOMER = "newcomer"
QCHAT_MESSAGE_TYPE_EXITER = "exiter"
QCHAT_MESSAGE_TYPE_LIKE = "like"
QCHAT_MESSAGE_TYPE_GEOJSON = "geojson"
QCHAT_MESSAGE_TYPE_CRS = "crs"
QCHAT_MESSAGE_TYPE_BBOX = "bbox"
QCHAT_MESSAGE_TYPE_POSITION = "position"
QCHAT_MESSAGE_TYPE_MODEL = "model"
QCHAT_MESSAGE_TYPE_SCRIPT = "script"

# QField integration
QFIELD_PLUGIN_INSTALLATION_URL = (
    "https://geotribu.github.io/qchat/usage/installation.html"
)
