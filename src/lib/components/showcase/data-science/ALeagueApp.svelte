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
	header={'A-League Women Recruitment Dashboard'}
	subheader={'2025'}
	bgColour={'#333fcf'}
	headerColour={'#fff'}
	subheaderColour={'#c0c0c0'}
>
	<div class="aleague-app-contents many-things-i-worked-on">
		<section class="background">
			<h2 class="background-header">Background</h2>
			<p>
				Having taken a fairly long break from working on football projects, I was inspired by the
				2025/26 A-League Women season that will kick off in late October 2025 (at the time of
				writing) and the league’s inclusion in Football Manager 2026. As an attempt to learn more
				about the league, clubs, and players ahead of the new season, I returned to Streamlit with a
				new perspective and new knowledge on learning to create a recruitment dashboard, inspired by
				Football Manager’s Data Hub.
			</p>
		</section>
		<Divider {...mutedDivider} thickness={'2px'} />
		<section class="site-within-a-site">
			<iframe
				src="https://alw-recruitment-dashboard.streamlit.app/?embed=true&embed_options=dark_theme&embed_options=show_toolbar&embed_options=hide_loading_screen"
				title="A-League Women Recruitment Dashboard"
				style="height: 100%; width: 100%;"
				allow="clipboard-read;clipboard-write;"
				loading="lazy"
			></iframe>
		</section>
		<section class="research">
			<Divider {...mutedDivider} thickness={'2px'} />
			<h2 class="research-header">Functions</h2>
			<p>
				• In a data-driven club's environment, the majority of decisions are driven and assisted by
				data, thus there is a need for the data to be available and accessible at key
				decision-makers’ fingertips. The dashboard addresses most of that concern, thanks to
				Streamlit Cloud’s infrastructure for hosting the dashboard and the data being stored on the
				cloud, allowing for immediate access and request from the dashboard.
				<br />
				• Streamlit also supports responsiveness, which allows the dashboard to be viewed on-the-go and
				during important moments where data can be used to support and present to relevant stakeholders
				such as coaches, sporting directors, head of recruitment, etc.
				<br />
				• The dashboard can also be used by the players, encouraging them to take more ownership of their
				data while also educating them on their own performance data that can be beneficial for their
				development and improvement on the pitch, which was inspired by Vosse de Boode’s
				<a
					href="https://trainingground.guru/ajax-player-portal-enabling-footballers-to-take-control-their-data/"
					target="_blank"
					rel="noopener"
					referrerpolicy="no-referrer-when-downgrade"
				>
					approach
				</a>
				for Ajax Amsterdam.
				<br />
				• In contrast to previous Streamlit dashboards that I made, this dashboard prioritises visualisation
				interactivity, which makes the dashboard feels more modern and allows for more data to be viewed,
				in contrast to serving static Matplotlib visualisations on the front-end.
				<br />
				• That does not mean Matplotlib visualisations are not used here, however, as the dashboard still
				allows the user to save visualisations created on the front-end by mirroring Plotly’s visualisations
				as close as possible.
			</p>
		</section>
		<section class="effects">
			<Divider {...mutedDivider} thickness={'2px'} />
			<h2 class="effects-header">Limitations</h2>
			<p>
				Since this was meant to be a one-off project, there were features and functionalities that
				had to be left off due to time and resource limitation. However, I hope that the dashboard
				serves as a foundation for better ideas with more time and resources, either by football
				organisations or sport technology-focused companies.
			</p>
		</section>
	</div>
</Expander>

<style>
	.aleague-app-contents {
		width: 100%;
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	.aleague-app-contents a {
		text-decoration: underline;
	}
</style>
