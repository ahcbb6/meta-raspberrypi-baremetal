HOMEPAGE = "https://github.com/raspberrypi/pico-sdk"
SUMMARY = "The Raspberry Pi Pico SDK (henceforth the SDK) provides the headers, libraries and build system necessary to write programs for the RP2040-based devices such as the Raspberry Pi Pico in C, C++ or assembly language."

LICENSE = "BSD-3-Clause"
LIC_FILES_CHKSUM = "file://LICENSE.TXT;md5=db74c933ca4b8bb864b9088bec194057"

require files/pico-sdk-version.inc

# TODO: use submodules fetcher for the SDK (it currently fails to recursively fetch submodules)
SRC_URI = "git://github.com/raspberrypi/pico-sdk.git;protocol=https;branch=master"
SRCREV = "${PICO_SDK_SRCREV}"
PV = "${PICO_SDK_VERSION}+git${SRCPV}"


# Patches required to allow us to use our own toolchain
SRC_URI:append = " file://use-native-tools-in-SDK.patch"
SRC_URI:append:class-native = " file://include-pthread-before-unused.patch"

EXTRA_OECMAKE:append = " -DPICO_GCC_TRIPLE=arm-oe-eabi"

PICO_SDK_INSTALLDIR = "${localstatedir}/pico-sdk/"

do_configure[noexec] = True
do_compile[noexec] = True

do_install(){
    install -d ${D}${PICO_SDK_INSTALLDIR}
    cp -r ${S}/* ${D}${PICO_SDK_INSTALLDIR}
}

SYSROOT_DIRS += "${PICO_SDK_INSTALLDIR}"
INHIBIT_SYSROOT_STRIP = True
BBCLASSEXTEND = "native"
