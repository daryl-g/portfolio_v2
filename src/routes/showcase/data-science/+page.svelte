<script lang="ts">
	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import Expander from '#lib/components/Expander.svelte';
</script>

<div class="layout-organiser-thingy">
	<ShowcaseHeader icon={'bar_chart'} title={'Data Science'} colour={'#ea7600'} />
	<div class="still-the-content-protecting-thingy">
		<h1>Work</h1>
		<Expander header={'Entain Australia & New Zealand'} bgColour={'#8545dc'} headerColour={'#fff'}>
			<p>Coming soon!</p>
		</Expander>
		<Expander header={'QUT Centre for Data Science'} bgColour={'#264394'} headerColour={'#fff'}>
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-25_154924607.png"
				alt="The poster of my research project about using machine learning to predict injuries for the AFL for the 2024 QUT Vacation Research program"
			/>
		</Expander>
		<h1>Projects</h1>
		<Expander
			header={'A-League Women Recruitment Dashboard'}
			subheader={'2025'}
			bgColour={'#333fcf'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<section class="site-within-a-site">
				<iframe
					src="https://alw-recruitment-dashboard.streamlit.app/?embed=true&embed_options=dark_theme&embed_options=show_padding&embed_options=hide_loading_screen"
					title="A-League Women Recruitment Dashboard"
					style="height: 100%; width: 100%;"
					allow="clipboard-read;clipboard-write;"
					loading="lazy"
				></iframe>
			</section>
		</Expander>
		<Expander
			header={'Olympic FC Data App'}
			subheader={'2022-2023'}
			bgColour={'#b20f0f'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<section class="site-within-a-site">
				<iframe
					src="https://olympicfc-data-app.streamlit.app/?embed=true&embed_options=dark_theme&embed_options=show_padding&embed_options=hide_loading_screen"
					title="A-League Women Recruitment Dashboard"
					style="height: 100%; width: 100%;"
					allow="clipboard-read;clipboard-write;"
					loading="lazy"
				></iframe>
			</section>
		</Expander>
		<Expander
			header={'Vietnam National Team Data App'}
			subheader={'2021'}
			bgColour={'#cb2028'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<section class="site-within-a-site">
				<iframe
					src="https://vietnam-nt-data-app.streamlit.app/?embed=true&embed_options=dark_theme&embed_options=show_padding&embed_options=hide_loading_screen"
					title="A-League Women Recruitment Dashboard"
					style="height: 100%; width: 100%;"
					allow="clipboard-read;clipboard-write;"
					loading="lazy"
				></iframe>
			</section>
		</Expander>
	</div>
</div>

<style>
	.layout-organiser-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		height: 95dvh;
		min-height: 0;
		margin-inline: auto;
	}

	.still-the-content-protecting-thingy {
		width: 90%;
		min-height: 0;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		margin-top: 2rem;
		margin-inline: auto;
	}

	.still-the-content-protecting-thingy h1 {
		width: fit-content;
		color: #0a002b;
		background-color: #ea7600;
		padding: 0.4rem 0.8rem;
		font-family: 'Roboto Slab', 'Noto Sans', system-ui, sans-serif;
		font-weight: 700;
		font-size: 1.3rem;
		border-radius: 20px;
	}

	.still-the-content-protecting-thingy p {
		color: #fff;
	}

	.site-within-a-site {
		width: 100%;
		height: 60dvh;
	}
</style>
