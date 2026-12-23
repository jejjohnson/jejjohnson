<h1 align="center">J. Emmanuel Johnson</h1>
<p align="center">Research scientist and scientific software engineer · differentiable Earth observation in JAX<br>UNEP IMEO · Methane Alert and Response System (MARS)</p>
<p align="center"><a href="https://jejjohnson.github.io/geostack/system-map"><b>System map</b></a> · <a href="https://jejjohnson.github.io/geoknowledge/">Knowledge base</a> · <a href="https://jejjohnson.github.io/geoknowledge/lexicon.html">Lexicon</a> · <a href="https://jejjohnson.github.io/geostack/"><b>GeoStack docs</b></a> · <a href="https://jejjohnson.github.io/research_notebook/">Research notebook</a> · <a href="https://linkedin.com/in/jejjohnson">LinkedIn</a> · <a href="https://twitter.com/jejjohnson">X / Twitter</a></p>
<hr>

<p>I build the systems that turn satellite and in-situ observations into numbers someone can act on, each with an honest error bar.
A method is written down once, coded once, tested on a world where the truth is known, and only then trusted with real data.
Three open repositories hold the pieces: <b>GeoKnowledge</b> for what a method is and why it works, <b>GeoStack</b> for the code, and <b>GeoBench</b> for the proof.</p>

<p align="center"><img src="assets/loop.svg" width="100%" alt="The loop: GeoKnowledge says what a method is and why it works; GeoStack is the code; GeoBench runs the code against a known truth and only what passes is written back as evidence; failures come back as gaps for research. Five uses read the knowledge base, through the Lexicon."></p>

<h2>One method's trip</h2>
<p>The loop is real for methane. An emission-rate method starts as a knowledge-base entry, becomes a function in <a href="https://github.com/jejjohnson/plumax">plumax</a>, is scored on a simulated Permian plume of known rate, and the entry then cites that run. Sea surface height is halfway there.</p>
<p align="center"><img src="assets/trip.svg" width="100%" alt="One method&#x27;s trip through the three repositories. Methane flux by integrated mass enhancement has made the whole trip; the Kalman update for sea surface height is halfway."></p>

<h2>The three repositories</h2>

<h3><a href="https://github.com/jejjohnson/geoknowledge">GeoKnowledge</a>: what a method is, and why it works</h3>
<p>Everything about the stack that is not library code. A knowledge base that takes a problem written as a sentence and says which methods answer it, why the others don't, and where in the libraries each one lives; plus six lenses for looking at a problem and eighteen courses for learning the tools.</p>
<p align="center"><img src="assets/geoknowledge_grid.svg" width="100%" alt="GeoKnowledge: a knowledge base of geoscience computing written as four books (literature, grammar, dictionary, encyclopedia), checked by the geokb tool, with lenses, courses and applications around it."></p>
<p>The whole knowledge base reads as one page, <a href="https://jejjohnson.github.io/geoknowledge/lexicon.html"><b>the Lexicon</b></a>: search a method and get what it does, what its name hides, its maths in one house notation, its code and the evidence on what it costs.</p>
<p align="center"><a href="https://jejjohnson.github.io/geoknowledge/lexicon.html"><img src="assets/lexicon.jpg" width="100%" alt="The Lexicon's page for the Kalman update: what it does, what its name hides, the verb it carries out, the courses that teach it, its maths, and its neighbours and code in GeoStack."></a></p>

<h3><a href="https://github.com/jejjohnson/geostack">GeoStack</a>: how it is done, in JAX</h3>
<p>Small libraries with one contract each, in four layers where imports only point down. A method is written once, in the library that owns its concept, then wrapped so it composes with the others into a pipeline.</p>
<p align="center"><img src="assets/stack_grid.svg" width="100%" alt="GeoStack&#x27;s libraries, about two dozen, in four layers. GeoModels on top, then GeoML, then GeoNumerics, with the GeoStack core for data and composition beside them; imports only point down."></p>

<h3><a href="https://github.com/jejjohnson/geobench">GeoBench</a>: does it actually work?</h3>
<p>Worlds with a known truth, simulated instruments, the knowledge base's plan run on what they see, and a score against the truth, so a method's claimed error becomes a measured one. The results go back to GeoKnowledge as evidence.</p>
<p align="center"><img src="assets/geobench_grid.svg" width="100%" alt="GeoBench: thirty scenarios with a known truth (methane, ocean, extremes), each with variants that should pass or fail, run on NumPy and GeoStack backends and scored against a tolerance; the results go back to GeoKnowledge as evidence."></p>

<h2>Spotlight: <a href="https://github.com/jejjohnson/geotoolz">GeoToolz</a></h2>
<p><b>Find the data, read it, cut it to size, compute on it: one composable stack.</b> Earth-observation work is the same moves every time, and most codebases rebuild that loop per project. GeoToolz gives each move its own package (nine of them now, six on GeoArray and three on xarray) and one small seam between neighbours: a <code>GeoSlice</code> is the request every catalog answers, a <code>GeoArray</code> is the NumPy or JAX array every reader returns and every operator takes, with its CRS and transform kept through the whole pipeline, and because operators are plain <a href="https://github.com/jejjohnson/pipekit">pipekit</a> objects, <i>tile → predict → stitch</i> is one more pipeline.</p>
<p>If you have used xarray, you know <b>split → apply → combine</b>. A geospatial pipeline is the same idea with more steps on either side.</p>
<p align="center"><img src="assets/split_apply.svg" width="100%" alt="The GeoToolz pipeline stage by stage: search an archive, catalog it, save what you need, stream it lazily, split into overlapping patches, apply an operator per patch, combine with a window-weighted merge and write a COG or Zarr; commit and publish are proposed. Under it, the package that owns each stage, what flows between them, where storage sits, and the pipekit Sequential that the middle three form."></p>
<p>It is also the engineering axis under the whole stack. The science axis says what each data level means, from raw instrument (L0) to derived products (L5); the compute between two levels is where the physics and inference live; and GeoToolz is how the data is stored, read, carried, patched, transformed and composed at every level.</p>
<p align="center"><img src="assets/levels.svg" width="100%" alt="GeoStack along the data-maturity axis: the science axis from L0 raw instrument to L5 derived products, with methane and sea surface height running along it; the compute step between each pair of levels and the libraries that do it; and the engineering axis from compose to store, with GeoToolz on GeoArray for observations and its xarray lane for model states."></p>
<details><summary><b>Built on</b>: the open-source projects GeoToolz stands on, and which of its packages uses each</summary>
<p>GeoToolz is a thin layer of seams. The heavy lifting is these projects, and the design leans on several of them directly: <a href="https://github.com/spaceml-org/georeader">georeader</a> is the engine behind reprojection, mosaics and windowed reads; <a href="https://github.com/developmentseed/obstore">obstore</a> and <a href="https://github.com/developmentseed/async-geotiff">async-geotiff</a> make cloud reads fast; <a href="https://github.com/earth-mover/icechunk">Icechunk</a> holds versioned repositories that geocloud reads at a snapshot. Thank you to their authors.</p>
<p><b>Storage and cloud</b></p><table><thead><tr><th>Project</th><th>What GeoToolz uses it for</th><th>In</th></tr></thead><tbody>
<tr><td><a href="https://github.com/developmentseed/obstore">obstore</a></td><td>one client pool for every bucket</td><td>cloud</td></tr>
<tr><td><a href="https://github.com/developmentseed/async-geotiff">async-geotiff</a></td><td>async windowed COG reads</td><td>cloud</td></tr>
<tr><td><a href="https://github.com/earth-mover/icechunk">Icechunk</a></td><td>versioned Zarr repositories</td><td>cloud</td></tr>
<tr><td><a href="https://github.com/zarr-developers/zarr-python">Zarr</a></td><td>chunked arrays for model states</td><td>cloud, catalog, patcher, ops</td></tr>
<tr><td><a href="https://github.com/fsspec/filesystem_spec">fsspec</a></td><td>file systems for xarray and pyarrow</td><td>cloud</td></tr>
<tr><td><a href="https://github.com/h5py/h5py">h5py</a></td><td>HDF5 reads</td><td>cloud</td></tr>
<tr><td><a href="https://github.com/Unidata/netcdf4-python">netCDF4</a></td><td>NetCDF reads</td><td>cloud, xrops, xrproducts</td></tr>
<tr><td><a href="https://github.com/h5netcdf/h5netcdf">h5netcdf</a></td><td>NetCDF through HDF5</td><td>catalog</td></tr>
<tr><td><a href="https://github.com/fhs/pyhdf">pyhdf</a></td><td>HDF4 products</td><td>cloud</td></tr>
<tr><td><a href="https://github.com/ecmwf/cfgrib">cfgrib</a></td><td>GRIB through xarray</td><td>xrproducts</td></tr>
</tbody></table>
<p><b>Rasters, geometry and projections</b></p><table><thead><tr><th>Project</th><th>What GeoToolz uses it for</th><th>In</th></tr></thead><tbody>
<tr><td><a href="https://github.com/spaceml-org/georeader">georeader</a></td><td>the engine behind reprojection, mosaics and windowed reads</td><td>array, ops, patcher, catalog, cloud, products</td></tr>
<tr><td><a href="https://github.com/rasterio/rasterio">rasterio</a></td><td>GDAL raster I/O</td><td>ops, patcher, catalog, cloud, products</td></tr>
<tr><td><a href="https://github.com/corteva/rioxarray">rioxarray</a></td><td>rasterio on xarray</td><td>patcher, catalog, xrops</td></tr>
<tr><td><a href="https://github.com/rasterio/affine">affine</a></td><td>the pixel-to-world transform</td><td>array, ops, products</td></tr>
<tr><td><a href="https://github.com/pyproj4/pyproj">pyproj</a></td><td>CRSs and transformations</td><td>every package</td></tr>
<tr><td><a href="https://github.com/shapely/shapely">Shapely</a></td><td>geometries</td><td>every package</td></tr>
<tr><td><a href="https://github.com/geopandas/geopandas">GeoPandas</a></td><td>vector tables, GeoParquet</td><td>catalog, ops, patcher, products</td></tr>
<tr><td><a href="https://github.com/xarray-contrib/xvec">xvec</a></td><td>vector data cubes</td><td>ops, patcher</td></tr>
<tr><td><a href="https://github.com/regionmask/regionmask">regionmask</a></td><td>masks from regions</td><td>xrops</td></tr>
<tr><td><a href="https://github.com/SciTools/cartopy">Cartopy</a></td><td>maps</td><td>xrops</td></tr>
</tbody></table>
<p><b>Catalogs and archives</b></p><table><thead><tr><th>Project</th><th>What GeoToolz uses it for</th><th>In</th></tr></thead><tbody>
<tr><td><a href="https://github.com/stac-utils/pystac">pystac</a></td><td>STAC items</td><td>catalog</td></tr>
<tr><td><a href="https://github.com/stac-utils/pystac-client">pystac-client</a></td><td>STAC search</td><td>catalog</td></tr>
<tr><td><a href="https://github.com/microsoft/planetary-computer-sdk-for-python">Planetary Computer</a></td><td>signed STAC assets</td><td>catalog</td></tr>
<tr><td><a href="https://github.com/nsidc/earthaccess">earthaccess</a></td><td>NASA Earthdata search and access</td><td>catalog</td></tr>
<tr><td><a href="https://github.com/google/earthengine-api">Earth Engine</a></td><td>the GEE source</td><td>catalog</td></tr>
<tr><td><a href="https://github.com/mercator-ocean/copernicus-marine-toolbox">Copernicus Marine</a></td><td>CMEMS products</td><td>xrproducts</td></tr>
<tr><td><a href="https://github.com/ecmwf/cdsapi">CDS API</a></td><td>ERA5 and the Climate Data Store</td><td>xrproducts</td></tr>
<tr><td><a href="https://github.com/duckdb/duckdb">DuckDB</a></td><td>lazy queries over the catalog</td><td>catalog</td></tr>
<tr><td><a href="https://github.com/apache/arrow">PyArrow</a></td><td>GeoParquet tables</td><td>catalog, xrproducts</td></tr>
</tbody></table>
<p><b>Arrays and compute</b></p><table><thead><tr><th>Project</th><th>What GeoToolz uses it for</th><th>In</th></tr></thead><tbody>
<tr><td><a href="https://github.com/numpy/numpy">NumPy</a></td><td>the base carrier</td><td>every package</td></tr>
<tr><td><a href="https://github.com/jax-ml/jax">JAX</a></td><td>jit, grad and vmap on a GeoArray</td><td>array</td></tr>
<tr><td><a href="https://github.com/pydata/xarray">xarray</a></td><td>the carrier for model states</td><td>the xarray lane, and most others</td></tr>
<tr><td><a href="https://github.com/dask/dask">Dask</a></td><td>out-of-core fields</td><td>patcher, products, xrops</td></tr>
<tr><td><a href="https://github.com/fferflo/einx">einx</a></td><td>named-axis operations</td><td>ops</td></tr>
<tr><td><a href="https://github.com/patrick-kidger/jaxtyping">jaxtyping</a></td><td>shapes in the type hints</td><td>ops, xrops</td></tr>
<tr><td><a href="https://github.com/google/grain">Grain</a></td><td>patch data loaders</td><td>patcher</td></tr>
<tr><td><a href="https://github.com/scipy/scipy">SciPy</a></td><td>filters, interpolation</td><td>ops, patcher, xrops</td></tr>
<tr><td><a href="https://github.com/scikit-image/scikit-image">scikit-image</a></td><td>image operators</td><td>ops, xrops</td></tr>
<tr><td><a href="https://github.com/scikit-learn/scikit-learn">scikit-learn</a></td><td>learned operators</td><td>ops, xrops</td></tr>
<tr><td><a href="https://github.com/PyWavelets/pywt">PyWavelets</a></td><td>wavelets</td><td>xrops</td></tr>
<tr><td><a href="https://github.com/ml31415/numpy-groupies">numpy-groupies</a></td><td>grouped reductions</td><td>xrops</td></tr>
<tr><td><a href="https://github.com/pandas-dev/pandas">pandas</a></td><td>times and tables</td><td>most packages</td></tr>
<tr><td><a href="https://github.com/matplotlib/matplotlib">Matplotlib</a></td><td>quick looks</td><td>ops, xrops</td></tr>
</tbody></table>
<p><b>Plumbing</b></p><table><thead><tr><th>Project</th><th>What GeoToolz uses it for</th><th>In</th></tr></thead><tbody>
<tr><td><a href="https://github.com/pydantic/pydantic">Pydantic</a></td><td>validated reader settings</td><td>products</td></tr>
<tr><td><a href="https://github.com/encode/httpx">HTTPX</a></td><td>archive APIs</td><td>xrproducts</td></tr>
<tr><td><a href="https://github.com/jd/tenacity">Tenacity</a></td><td>retries</td><td>catalog</td></tr>
<tr><td><a href="https://github.com/BrianPugh/cyclopts">Cyclopts</a></td><td>the catalog command line</td><td>catalog</td></tr>
<tr><td><a href="https://github.com/Delgan/loguru">Loguru</a></td><td>logging</td><td>catalog, xrproducts</td></tr>
<tr><td><a href="https://github.com/mit-ll-responsible-ai/hydra-zen">hydra-zen</a></td><td>configs from operators</td><td>ops</td></tr>
<tr><td><a href="https://github.com/joblib/joblib">joblib</a></td><td>parallel fits</td><td>ops</td></tr>
</tbody></table>
<p><sub>From the rest of the stack: <a href="https://github.com/jejjohnson/pipekit">pipekit</a> (operators, pipelines, training loops), <a href="https://github.com/jejjohnson/functax">functax</a> (interpolation), <a href="https://github.com/jejjohnson/geophysix">geophysix</a> (physical constants and the ellipsoid), <a href="https://github.com/jejjohnson/radiomax">radiomax</a> (radiometry), <a href="https://github.com/jejjohnson/gridax">gridax</a> and <a href="https://github.com/jejjohnson/diagnostix">diagnostix</a> (on the xarray lane).</sub></p></details>

<h2>How it came together</h2>
<p>None of this is a fresh start. It began with oceanography and mathematics, went through manifold learning on hyperspectral images, kernel methods, Gaussian processes and information theory for a PhD in Valencia, then ocean mapping and benchmarks in Grenoble, climate extremes at CSIC-UCM IGEO, and now methane. Each stage left papers and code behind, and 2026 is the year the code was rebuilt so the pieces fit.</p>
<p align="center"><img src="assets/timeline.svg" width="100%" alt="A timeline from 2009 to 2026, year by year: where the work was done, every paper (lead author in bold, coloured by topic), the code written for it at the time, and the GeoStack packages that now handle that work."></p>
<p><sub>Renamed on the way: finitevolX is now <a href="https://github.com/jejjohnson/gridax">gridax</a>, somax is <a href="https://github.com/jejjohnson/sesmax">sesmax</a>, xtremax lives in pyrox-xtreme, xrtoolz moved into <a href="https://github.com/jejjohnson/geotoolz">GeoToolz</a>, and optax_bayes is <code>argminax.blr</code>.</sub></p>

<h2>Case studies</h2>
<h3>Methane: from radiance to emission rate</h3>
<p>Detecting and quantifying methane plumes from EMIT, Sentinel-2 and Landsat 8/9. A layered Beer–Lambert forward model in <a href="https://github.com/jejjohnson/radtrax">radtrax</a> gives the matched-filter target and every Jacobian by autodiff. <a href="https://github.com/jejjohnson/plumax">plumax</a> turns the column enhancement into an emission rate in kg/h.</p>
<h3>Sea surface height: from altimetry tracks to gap-free maps</h3>
<p>Mapping the ocean's mesoscale from sparse along-track altimetry. <b><a href="https://arxiv.org/abs/2309.15599">OceanBench: The Sea Surface Height Edition</a></b> (NeurIPS 2023, Datasets and Benchmarks) is the ancestor of GeoBench. The methods range from optimal interpolation and neural fields to quasi-geostrophic models in <a href="https://github.com/jejjohnson/sesmax">sesmax</a> inside 4D-Var.</p>

<details><summary><b>The method</b>: every problem climbs the same six-step ladder, from a simple model to amortized inference</summary>
<p>Step 2, a slow but trusted physics-based inversion, is the oracle every faster learned method must match before it ships. GeoBench is where that match is checked.</p>
</details>

<h2>How I work</h2>
<ul>
<li><b>Write it down first.</b> Every method gets an entry in GeoKnowledge, in one house notation, before or beside its code.</li>
<li><b>JAX all the way down.</b> Equinox modules, with <code>jit</code>, <code>vmap</code> and <code>grad</code> through the physics, and float64 where the maths needs it.</li>
<li><b>Tested against the truth.</b> Parity with the code it replaces, autodiff against finite differences, closed-form oracles, and a bench run on a known world before a claim is made.</li>
<li><b>Small packages, explicit seams.</b> Heavy dependencies sit behind optional extras, and everything is open source (MIT, and Apache-2.0 for gridax).</li>
</ul>
<p><b>Interests:</b> atmospheric retrievals · data assimilation · Gaussian processes and uncertainty quantification · neural fields · extremes · ML for dynamical systems.</p>

<details><summary><b>Built on</b></summary>
<p>GeoStack stands on the shoulders of these open-source projects, and the packages above are designed to compose with them rather than replace them.</p>
<p><b>JAX numerics</b> · <a href="https://github.com/jax-ml/jax">JAX</a> · <a href="https://github.com/patrick-kidger/equinox">Equinox</a> · <a href="https://github.com/patrick-kidger/jaxtyping">jaxtyping</a> · <a href="https://github.com/patrick-kidger/lineax">lineax</a> · <a href="https://github.com/patrick-kidger/diffrax">diffrax</a> · <a href="https://github.com/patrick-kidger/optimistix">optimistix</a> · <a href="https://github.com/pnkraemer/matfree">matfree</a> · <a href="https://github.com/ASEM000/finitediffx">finitediffx</a> · <a href="https://github.com/f0uriest/interpax">interpax</a> · <a href="https://github.com/fferflo/einx">einx</a> · <a href="https://github.com/arogozhnikov/einops">einops</a></p>
<p><b>Probabilistic ML and training</b> · <a href="https://github.com/pyro-ppl/numpyro">NumPyro</a> · <a href="https://github.com/google-deepmind/optax">Optax</a> · <a href="https://github.com/danielward27/flowjax">FlowJAX</a> · <a href="https://github.com/blackjax-devs/blackjax">BlackJAX</a> · <a href="https://github.com/google/grain">Grain</a> · <a href="https://github.com/google/orbax">Orbax</a></p>
<p><b>Geospatial data</b> · <a href="https://github.com/pydata/xarray">xarray</a> · <a href="https://github.com/spaceml-org/georeader">georeader</a> · <a href="https://github.com/rasterio/rasterio">rasterio</a> · <a href="https://github.com/corteva/rioxarray">rioxarray</a> · <a href="https://github.com/geopandas/geopandas">GeoPandas</a> · <a href="https://github.com/shapely/shapely">Shapely</a> · <a href="https://github.com/pyproj4/pyproj">pyproj</a> · <a href="https://github.com/xarray-contrib/xvec">xvec</a> · <a href="https://github.com/regionmask/regionmask">regionmask</a> · <a href="https://github.com/xgcm/xrft">xrft</a></p>
<p><b>Cloud-native storage and catalogs</b> · <a href="https://github.com/developmentseed/obstore">obstore</a> · <a href="https://github.com/developmentseed/async-geotiff">async-geotiff</a> · <a href="https://github.com/zarr-developers/zarr-python">Zarr</a> · <a href="https://github.com/fsspec/filesystem_spec">fsspec</a> · <a href="https://github.com/dask/dask">Dask</a> · <a href="https://github.com/duckdb/duckdb">DuckDB</a> · <a href="https://github.com/apache/arrow">PyArrow</a> · <a href="https://github.com/stac-utils/pystac">pystac</a> · <a href="https://github.com/stac-utils/pystac-client">pystac-client</a></p>
<p><b>Data access</b> · <a href="https://github.com/nsidc/earthaccess">earthaccess</a> · <a href="https://github.com/microsoft/planetary-computer-sdk-for-python">Planetary Computer</a> · <a href="https://github.com/google/earthengine-api">Earth Engine</a> · <a href="https://github.com/mercator-ocean/copernicus-marine-toolbox">Copernicus Marine</a> · <a href="https://github.com/ecmwf/cdsapi">CDS API</a> · <a href="https://hitran.org/hapi/">HITRAN</a></p>
</details>
<p align="center"><sub>Figures drawn in Python, in the GeoStack figure style</sub></p>
