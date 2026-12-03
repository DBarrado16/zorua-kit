# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['..\\..\\..\\..\\..\\..\\..\\..\\Downloads\\CredOps_Tools\\cred_tools\\tools\\LaZagne\\Windows\\laZagne.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=['lazagne.softwares.browsers.mozilla', 'lazagne.softwares.browsers.chromium_based', 'lazagne.softwares.browsers.ie', 'lazagne.softwares.browsers.ucbrowser', 'lazagne.softwares.chats.pidgin', 'lazagne.softwares.chats.psi', 'lazagne.softwares.chats.skype', 'lazagne.softwares.databases.dbvis', 'lazagne.softwares.databases.postgresql', 'lazagne.softwares.databases.robomongo', 'lazagne.softwares.databases.sqldeveloper', 'lazagne.softwares.databases.squirrel', 'lazagne.softwares.games.galconfusion', 'lazagne.softwares.games.kalypsomedia', 'lazagne.softwares.games.roguestale', 'lazagne.softwares.games.turba', 'lazagne.softwares.git.gitforwindows', 'lazagne.softwares.mails.outlook', 'lazagne.softwares.mails.thunderbird', 'lazagne.softwares.maven.mavenrepositories', 'lazagne.softwares.memory.keepass', 'lazagne.softwares.memory.memorydump', 'lazagne.softwares.memory.onepassword', 'lazagne.softwares.multimedia.eyecon', 'lazagne.softwares.php.composer', 'lazagne.softwares.svn.tortoise', 'lazagne.softwares.sysadmin.apachedirectorystudio', 'lazagne.softwares.sysadmin.coreftp', 'lazagne.softwares.sysadmin.cyberduck', 'lazagne.softwares.sysadmin.filezilla', 'lazagne.softwares.sysadmin.filezillaserver', 'lazagne.softwares.sysadmin.ftpnavigator', 'lazagne.softwares.sysadmin.iisapppool', 'lazagne.softwares.sysadmin.iiscentralcertp', 'lazagne.softwares.sysadmin.keepassconfig', 'lazagne.softwares.sysadmin.mRemoteNG', 'lazagne.softwares.sysadmin.opensshforwindows', 'lazagne.softwares.sysadmin.openvpn', 'lazagne.softwares.sysadmin.puttycm', 'lazagne.softwares.sysadmin.rclone', 'lazagne.softwares.sysadmin.rdpmanager', 'lazagne.softwares.sysadmin.unattended', 'lazagne.softwares.sysadmin.vnc', 'lazagne.softwares.sysadmin.winscp', 'lazagne.softwares.sysadmin.wsl', 'lazagne.softwares.wifi.wifi', 'lazagne.softwares.windows.autologon', 'lazagne.softwares.windows.cachedump', 'lazagne.softwares.windows.credfiles', 'lazagne.softwares.windows.credman', 'lazagne.softwares.windows.hashdump', 'lazagne.softwares.windows.lsa_secrets', 'lazagne.softwares.windows.ppypykatz', 'lazagne.softwares.windows.vault', 'lazagne.softwares.windows.vaultfiles', 'lazagne.softwares.windows.windows', 'lazagne.config.crypto.pyDes', 'lazagne.config.crypto.pyaes', 'pyasn1', 'pyasn1.codec', 'pyasn1.codec.der', 'pyasn1.codec.der.decoder', 'pyasn1.codec.native', 'pyasn1.type', 'pyasn1.type.univ', 'pyasn1.type.tag', 'pyasn1.type.namedtype', 'pyasn1.type.constraint', 'configparser'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='svcdata',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
