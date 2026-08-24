---
title: 해양-대기 분야의 자료 형식들
description: "해양·대기 분야에서 다루는 이진 자료와 NetCDF 형식을 Fortran·C·Python 코드 예제로 읽고 쓰는 법, 그리고 관련 응용 프로그램들을 훑어봅니다."
summary: "해양·대기 분야에서 다루는 이진 자료와 NetCDF 형식을 Fortran·C·Python 코드 예제로 읽고 쓰는 법, 그리고 관련 응용 프로그램들을 훑어봅니다."
author: 김동훈
tags: [자료형식, NetCDF, Binary]
date: 2019-01-23
slug: "DataFormat"
aliases: ["/DataFormat/"]
---


### Binary(이진) data

* 텍스트 파일: 인간 친화적 데이터
* 이진 파일: 컴퓨터 친화적 데이터
* NetCDF, Grib, HDF5 등 :<br>이진 파일의 일종으로 컴퓨터 친화적이지만, 인간 친화적이기도 함<br>![binary_format](/images/DataFormat/binary_format.png)

### Binary format data 읽고 쓰기

* Fortran: binary data 읽고 쓰기<br>![read_bin_fortran](/images/DataFormat/read_bin_fotran.png)

* C: binary data 읽고 쓰기<br>![read_bin_c](/images/DataFormat/read_bin_c.png)

* Python: binary data 읽고 쓰기<br>![read_bin_python](/images/DataFormat/read_bin_python.png)

---

### NetCDF 란?

[![nc_header](/images/DataFormat/nc_header.png)](/images/DataFormat/nc_header.png)

---

### NetCDF 응용 프로그램들

* [CDAT (Climate Data Analysis Tool)](http://www.unidata.ucar.edu/software/netcdf/software.html#CDAT)
* [CDO (Climate Data Operators)](http://www.unidata.ucar.edu/software/netcdf/software.html#CDO)
* [CSIRO MATLAB/netCDF interface](http://www.unidata.ucar.edu/software/netcdf/software.html#CSIRO-MATLAB)
* [FERRET](http://www.unidata.ucar.edu/software/netcdf/software.html#FERRET)
* [GDAL (Geospatial Data Abstraction Library)](http://www.unidata.ucar.edu/software/netcdf/software.html#GDAL)
* [GMT (Generic Mapping Tools)](http://www.unidata.ucar.edu/software/netcdf/software.html#GMT)
* [GrADS (Grid Analysis and Display System)](http://www.unidata.ucar.edu/software/netcdf/software.html#GrADS)
* HDF (Hierarchical Data Format) interface
* [JSON format with the ncdump-json utility](http://www.unidata.ucar.edu/software/netcdf/software.html#JSON)
* [NCL (NCAR Command Language)](http://www.unidata.ucar.edu/software/netcdf/software.html#NCL)
* [NCO (NetCDF Operators)](http://www.unidata.ucar.edu/software/netcdf/software.html#NCO)
* [ncview](http://www.unidata.ucar.edu/software/netcdf/software.html#ncview)
* [OPeNDAP (formerly DODS)](http://www.unidata.ucar.edu/software/netcdf/software.html#OPeNDAP)
* [OpenDX (formerly IBM Data Explorer)](http://www.unidata.ucar.edu/software/netcdf/software.html#OpenDX)
* [Weather and Climate Toolkit (WCT)](http://www.unidata.ucar.edu/software/netcdf/software.html#WCT)
* [AVS](http://www.unidata.ucar.edu/software/netcdf/software.html#AVS)
* [IDL Interface](http://www.unidata.ucar.edu/software/netcdf/software.html#IDL)
* [MATLAB](http://www.unidata.ucar.edu/software/netcdf/software.html#MATLAB)
* …, …, …

---

### Sample NetCDF example

```json
netcdf simple_xy {
dimensions:
   x = 6 ;
   y = 12 ;
variables:
   int data(x, y) ;
data:
 data =
  0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11,
  12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23,
  24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35,
  36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47,
  48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59,
  60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71 ;
}
```



* Fortran: Simple NetCDF example<br>![nc_ex_fortran](/images/DataFormat/nc_ex_fortran.png)

* C: Simple NetCDF example<br>![nc_ex_c](/images/DataFormat/nc_ex_c.png)

* Python: Simple NetCDF example<br>[![nc_ex_python](/images/DataFormat/nc_ex_python.png)](/images/DataFormat/nc_ex_python.png)

  ```python
  from netCDF4 import Dataset
  
  NX = 6; NY = 12
  file_name = 'simple_xy.nc'
  
  with Dataset(file_name, 'w') as fout:
      fout.createDimension('x', NX)
      fout.createDimension('y', NY)
      
      data = fout.createVariable('data','f',('x','y'))
      for i in range(NX):
          for j in range(NY):
              data[i,j] = i * NY + j
  print("*** SUCCESS writing : %s"%file_name)
  ```

  ------

  <center>- END -</center>

  ------

  <br><br>

  <br>