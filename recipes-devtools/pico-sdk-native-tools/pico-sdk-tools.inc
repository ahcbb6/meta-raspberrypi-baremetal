HOMEPAGE = "https://github.com/raspberrypi/pico-sdk"

LICENSE = "BSD-3-Clause"
LIC_FILES_CHKSUM = "file://${S}/../../LICENSE.TXT;md5=db74c933ca4b8bb864b9088bec194057"

SRC_URI = "git://github.com/raspberrypi/pico-sdk.git;protocol=https;branch=master"

require files/pico-sdk-version.inc

# Move these two to an inc file, get it off the layer.conf
SRCREV = "${PICO_SDK_SRCREV}"
PV = "${PICO_SDK_VERSION}+git${SRCPV}"

B = "${WORKDIR}/build"
S = "${UNPACKDIR}/${BP}/tools/${BPN}"

inherit cmake native

do_install(){
    install -d ${D}${bindir}
    install -m 0775 ${B}/${BPN} ${D}/${bindir}/
}

OECMAKE_GENERATOR = "Unix Makefiles"
