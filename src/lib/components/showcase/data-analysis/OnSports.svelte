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

	// Custom component
	import Expander from '#lib/components/Expander.svelte';
	import Divider from '#lib/components/Divider.svelte';
</script>

<Expander header={'VTVCab - On Sports'} bgColour={'#ec1c24'} headerColour={'#fff'}>
	<div class="on-sports-thingy project-thingies">
		<section class="on-sports-artifacts project-artifacts">
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_185136.png"
				alt="My visualisation depicting Vietnam's Nguyen Quang Hai's touches at the 2024 AFF Cup being shown on VTVCab's Decoded TV show"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_185128.png"
				alt="A wider angle of the Decoded studio with my visualisation depicting Nguyen Quang Hai's touches at the 2022 AFF Cup being shown on the wide screen"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_184858.png"
				alt="My visualisation depicting Barcelona's Dani Alves's touches against Atletico Madrid in the 2021/22 La Liga season being shown on VTVCab's Decoded TV show"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_184849.png"
				alt="A wider angle of the Decoded studio with my visualisation depicting Barcelona's Dani Alves's touches against Atletico Madrid in the 2021/22 La Liga season being shown on the wide screen"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_184817.png"
				alt="My visualisation depicting Barcelona's passing network against Atletico Madrid in the 2021/22 La Liga season being shown on VTVCab's Decoded TV show"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/screenshot_20261021_184755.png"
				alt="A wider angle of the Decoded studio with my visualisation depicting Barcelona's passing network against Atletico Madrid in the 2021/22 La Liga season being shown on the wide screen"
			/>
		</section>
		<div class="on-sports-contents project-contents">
			<section class="background">
				<h2 class="background-header">Background</h2>
				<p>
					VTVCab is a Vietnamese-based cable television company and a subsidiary of VTV, Vietnam's
					national television company. In 2022, On Sports, VTVCab's sports-focused channels, debuted
					a new TV show titled 'Decoded', which focused on analysing football teams and players
					through the lens of football coaches.
				</p>
				<p>
					For their two debut episodes, I was approached by the producers of the TV show to produce
					visualisations which were to be shown during specific segments. The first episode focused
					on Vietnam men's national team's performance at the 2020 ASEAN Cup and the individual
					contribution of the players to the ASEAN Cup title. The second episode analysed
					Barcelona's resurgence under manager Xavi Hernández during the 2021/22 Spanish La Liga
					season.
				</p>
			</section>
			<section class="research">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="research-header">Challenges</h2>
				<p><b>Delivering enough information to the right audience group</b></p>
				<p>
					Prior to the approach from VTVCab, my visualisations were mainly aimed at different groups
					of audience, including football fans on Facebook and Twitter, and football coaches. For
					each audience group, the required information and how the visualisations were interpreted
					were completely different.
				</p>
				<p>
					For casual football fans on social media, the visualisations give them talking points that
					can be discussed with other fans who support the same team, players, or different teams
					within the same league. For more knowledgeable fans, the visualisations provide in-depth
					information that allow them to deepen their understand of their favourite team
					specifically and football in general, information that would be hard to come by without
					deeper education and interaction with football tactics and data.
				</p>
				<p>
					In contrast, football coaches require much more information from visualisations, but such
					information need to be condensed, precise, and easy to consume within a short period of
					time. As such, visualisations need to be informative to give coaches enough information at
					a quick glance to assist their preparation for tactics, training, and player conditions.
					There should also be rooms for further questions and information when coaches require more
					information for planning and analysing purposes.
				</p>
				<p>
					TV audience, however, is very broad and can have different levels of understanding
					regarding football tactics. They also have different purposes when watching the TV show,
					ranging from casual watching for entertainment to seeking to deepen their understanding of
					their favourite team or player using tactics and data. The visualisations also need to
					provide talking points for the show's hosts and follow the script instead of being the
					centre of attention like they would be on a social media post.
				</p>
			</section>
			<section class="effects">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="effects-header">Deliverables</h2>
				<div class="on-sports-effects project-effects">
					<img
						src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/quanghai_touches.jpg"
						alt="The original version of my visualisation depicting Nguyen Quang Hai's touches at the 2022 AFF Cup"
					/>
					<img
						src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/danialves_touches.png"
						alt="The original version of my visualisation depicting Barcelona's Dani Alves's touches against Atletico Madrid in the 2021/22 La Liga season"
					/>
					<img
						src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/barcelona_passing_network.png"
						alt="The original version of my visualisation depicting Barcelona's passing network against Atletico Madrid in the 2021/22 La Liga season"
					/>
				</div>
				<p>
					Both episodes, along with the visualisations, were broadcasted on VTVCab's sports-centric
					channel On Sports to millions of viewers during primetime slots and also reached more
					viewers on rebroadcasted sections in the few weeks after the broadcasted days. The
					visualisations became a focal talking point of the two episodes as they were used to
					analyse player and team performances, and support many opinions and arguments made by the
					hosts.
				</p>
				<Divider {...mutedDivider} thickness={'3px'} />
				<p>
					While it was surreal to see the visualisations being shown on a TV show and to many
					viewers, I also learned from the mistakes that I made while delivering the visualisations
					to the show.
				</p>
				<p>
					The first batch of visualisations about Vietnam men's national team were originally made
					in English to be posted on social media, and they were not translated over to Vietnamese
					when delivered. The second batch of visualisations about Barcelona's performance were
					corrected and translated to Vietnamese for ease of understanding.
				</p>
				<p>
					Choosing touch maps and passing networks without prior explanations of how to interpret
					such visualisations and without highlighting the relevant data points to the topics
					discussed were two major mistakes that I made due to a lack of experience and foresight.
					If given the chance to deliver such visualisations again with the knowledge that I have at
					the time of writing this, I would choose a heatmap instead of a touch map for ease of
					understanding and quicker interpretation, while removing irrelevant data points on the
					passing network or convert the passing networks into pass sonars that focus on the players
					being discussed.
				</p>
			</section>
		</div>
	</div>
</Expander>

<style>
	.on-sports-effects {
		justify-content: flex-start;
	}

	.on-sports-effects img {
		display: block;
		width: auto;
		height: auto;
		max-width: 100%;
		max-height: 18rem;
		object-fit: contain;
	}
</style>
