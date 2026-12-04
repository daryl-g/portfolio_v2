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

<Expander header={'Brisbane Roar FC'} bgColour={'#ff6000'} headerColour={'#fff'}>
	<div class="roar-contents project-contents">
		<section class="collaborators">
			<h2 class="collaborators-header">Team</h2>
			<ul class="collaborators-list">
				<li>
					<a
						href="https://www.linkedin.com/in/zachary-m-anderson/"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						• Zac Anderson, Chief Operating Officer
					</a>
				</li>
			</ul>
		</section>
		<section class="background">
			<Divider {...mutedDivider} thickness={'3px'} />
			<h2 class="background-header">Background</h2>
			<p>
				Ahead of the 2023 January transfer window, I was approached by Brisbane Roar to assist with
				finding recruitment targets using data and identify areas of the team that could be
				improved. Working directly with the club's Chief Operating Officer, I assessed the squad
				during the 2023/24 season using data and recommended players to retain and positions that
				could be improved. I was also encouraged to develop two shortlists using data for Australian
				players and foreign players to find transfer targets that complied with the A-League Men's
				registration rules.
			</p>
		</section>
		<section class="research">
			<Divider {...mutedDivider} thickness={'3px'} />
			<h2 class="research-header">Process</h2>
			<h3><b>Challenges</b></h3>
			<p>
				• Due to the small number of professional football clubs in Australia, the number of
				available players to recruit was limited. This was made more challenging due to the lack of
				data available for the divisions below the A-League, which was the highest level in the
				Australian football pyramid. Many state leagues were not properly covered by football data
				providers, which meant it was challenging to find high-performing players without a
				traditional scouting system.
				<br />
				• The league also imposed a salary cap and limited the number of foreign players that could be
				signed by each team. Because Brisbane Roar had already signed the maximum number of foreign players
				allowed and have already determined the budget for signing foreign players for next season, I
				was asked to only consider players from overlooked markets such as lower North & South American
				leagues and Asian leagues.
			</p>
			<h3><b>Process</b></h3>
			<p>
				I worked directly and discussed with the club's Chief Operating Officer regarding the club's
				expectations, criteria, and available budget for signing players during the 2023 January and
				July-September transfer windows. Combining with my own analysis of the team's playing style
				and players at the time, I used the understanding and knowledge gained from the discussions
				and analysis to build two shortlists that were presented to the COO.
			</p>
			<p>
				Taking into account the data availability for different leagues that were on my list, I
				opted to use Opta data to find players from top divisions in Australia, across Asia, North &
				South America, while Wyscout data was used when looking for players from lower divisions in
				the aforementioned regions, occasionally their data were merged for comparison and
				normalisation purposes. This was done by determining the difference in value for metrics
				that were covered by both providers, then used the average value between the two providers
				plus the difference to get as close to the true value as possible.
			</p>
			<p>
				Player data were normalised and compared against each other using Opta's team and league
				quality rankings to account for the difference in quality between different leagues across
				the world. The data then were benchmarked against the data of Brisbane Roar's existing
				players and filtered to retain the top 1% for each position required by the club's COO.
			</p>
			<p>
				Due to the lack of recruitment-related data from providers including current contract
				length, current salary, etc., the remaining targets were then manually scouted and
				determined affordability through publicly-available data via Transfermarkt, Capology, and
				Football Manager's database. Shortlists of players whose data stood out and were affordable
				were compiled and presented to the club's COO, along with a summary of their data compared
				against other players in the shortlist and against Brisbane Roar's own players.
			</p>
		</section>
		<section class="effects">
			<Divider {...mutedDivider} thickness={'3px'} />
			<h2 class="effects-header">Effects</h2>
			<p>
				After the shortlists were presented to the club's COO, many shortlisted players were then
				internally scouted by the club's staff and enquired about their affordability and
				willingness to join the club. While no shortlisted players were officially signed, the club
				have adopted the data-driven recruitment method that was introduced during the project for
				future seasons.
			</p>
		</section>
	</div>
</Expander>

<style>
	.roar-contents {
		width: 99%;
		margin: 1rem 0;
		margin-inline: auto;
	}
</style>
