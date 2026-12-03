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
			<div class="qut-contents project-contents">
				<img
					src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-25_154924607.png"
					alt="The poster of my research project about using machine learning to predict injuries for the AFL for the 2024 QUT Vacation Research program"
				/>
				<p>
					While undertaking my study at QUT, I had the opportunity to take on a summer research
					project that focused on developing a machine learning model to predict injuries in AFL
					athletes using GPS-collected data. The project was also supervised by Associate Professor
					Kerrie Mengersen, who was QUT’s Director of Centre for Data Science.
				</p>
				<p>
					Having done most of my data work on Python and on football/soccer, it was a breathe of
					fresh air to shift my focus onto a different sport and worked extensively on R throughout
					this project. This project also gave me the opportunity to do a lot of research on machine
					learning and how past studies have used algorithms and models to predict injuries in the
					AFL and other sports.
				</p>
				<p>
					In the end, the results that I found from the study align with past studies and my own
					hypotheses about injuries. If an athlete accelerates, decelerates, or changes speed more
					often during a long and extended training or game session, the likelihood of sustaining a
					high severity injury increases significantly. This leads to a lot of pressure being
					applied onto the athlete’s lower limb, especially on the knees.
				</p>
			</div>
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
			<div class="olympic-app-contents project-contents">
				<p>
					An upgrade on the Vietnam data dashboard, this was an semi-internal project that I did
					while working with Olympic FC to assist the coaching staff with accessing data and
					creating visualisations. I took the lessons learned from the previous dashboard, along
					with more inspirations from Football Manager’s Data Hub, to improve this dashboard and
					adapt to fit the needs of the coaching staff. I also used this dashboard to slowly
					introduce new visualisations to the coaches, allowing them to pick the ones that would
					help them with session planning and analysing upcoming oppositions.
				</p>
				<p>
					Using raw event data from Opta that have been processed using Pandas and Numpy, the data
					were then visualised through Matplotlib and Mplsoccer, and the visualisations would be
					displayed on the Streamlit dashboard. The dashboard was also able to map user inputs
					regarding which player they want to view the data of to that player’s Opta ID.
				</p>
				<p>
					With the introduction of this dashboard during the 2022 season, it helped Olympic
					maintained their top four status in the NPL Queensland while also qualified for their
					third consecutive Grand Final. It was also helpful that I worked with a coaching staff who
					was very open to new information and insights gained from data, especially head coach Ben
					Cahn who gave me very constructive feedback and a clear idea of what he was looking for
					from this dashboard.
				</p>
			</div>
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

	.project-contents {
		width: 100%;
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}

	.project-contents p {
		color: #fff;
		font-family: 'Inter', system-ui, sans-serif;
		font-weight: 400;
		font-size: 1.05rem;
	}
</style>
