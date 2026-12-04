<script lang="ts">
	const mutedDivider: {
		startColor: string;
		middleColor: string;
		endColor: string;
	} = {
		startColor: '#c0c0c01a',
		middleColor: '#c0c0c01a',
		endColor: '#c0c0c01a'
	};

	// Custom components
	import Expander from '#lib/components/Expander.svelte';
	import Divider from '#lib/components/Divider.svelte';
</script>

<Expander
	header={'Olympic FC Data App'}
	subheader={'2022-2023'}
	bgColour={'#b20f0f'}
	headerColour={'#fff'}
	subheaderColour={'#c0c0c0'}
>
	<div class="olympic-app-contents many-things-i-worked-on">
		<section class="background">
			<h2 class="background-header">Background</h2>
			<p>
				An upgrade on the Vietnam data dashboard, this was an semi-internal project that I did while
				working with Olympic FC to assist the coaching staff with accessing data and creating
				visualisations. I took the lessons learned from the previous dashboard, along with more
				inspirations from Football Manager’s Data Hub, to improve this dashboard and adapt to fit
				the needs of the coaching staff. I also used this dashboard to slowly introduce new
				visualisations to the coaches, allowing them to pick the ones that would help them with
				session planning and analysing upcoming oppositions.
			</p>
		</section>
		<Divider {...mutedDivider} thickness={'2px'} />
		<section class="site-within-a-site">
			<iframe
				src="https://olympicfc-data-app.streamlit.app/?embed=true&embed_options=dark_theme&embed_options=show_padding&embed_options=hide_loading_screen"
				title="Olympic FC Data App"
				style="height: 100%; width: 100%;"
				allow="clipboard-read;clipboard-write;"
				loading="lazy"
			></iframe>
		</section>
		<section class="research">
			<Divider {...mutedDivider} thickness={'2px'} />
			<h2 class="research-header">Functions</h2>
			<p>
				Using raw event data from Opta that have been processed using Pandas and Numpy, the data
				were then visualised through Matplotlib and Mplsoccer, and the visualisations would be
				displayed on the Streamlit dashboard. The dashboard was also able to map user inputs
				regarding which player they want to view the data of to that player’s Opta ID.
			</p>
		</section>
		<section class="effects">
			<Divider {...mutedDivider} thickness={'2px'} />
			<h2 class="effects-header">Results</h2>
			<p>
				With the introduction of this dashboard during the 2022 season, it helped Olympic maintained
				their top four status in the NPL Queensland while also qualified for their third consecutive
				Grand Final. It was also helpful that I worked with a coaching staff who was very open to
				new information and insights gained from data, especially head coach Ben Cahn who gave me
				very constructive feedback and a clear idea of what he was looking for from this dashboard.
			</p>
		</section>
	</div>
</Expander>

<style>
	.olympic-app-contents {
		width: 100%;
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}
</style>
