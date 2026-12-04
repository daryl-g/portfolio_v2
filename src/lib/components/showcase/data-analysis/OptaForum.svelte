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

<Expander header={'Opta Forum 2023'} bgColour={'#f671ff'} headerColour={'#fff'}>
	<div class="opta-forum-thingy project-thingies">
		<section class="opta-forum-artifacts project-artifacts">
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2024/12/image_2024-12-25_134603813.png"
				alt="Opta Forum 2023 announcement of my research project, titled 'Using Data to Evaluate the Efficiency of Channel Attacks and Defence'"
			/>
			<Divider {...mutedDivider} thickness={'3px'} />
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/opta_forum_poster.jpg"
				alt="Project poster presented at the Opta Forum 2023"
			/>
			<div class="presentation-button">
				<a
					class="presentation-link"
					href="https://drive.google.com/file/d/1L6nxf7FK86vjc1pDMozRnkO-GJJZdA3b/view?usp=sharing"
					target="_blank"
					rel="noopener"
					referrerpolicy="no-referrer-when-downgrade"
				>
					<button type="button"
						>View full presentation here! <span class="material-symbols-outlined"
							>arrow_outward</span
						></button
					>
				</a>
			</div>
		</section>
		<div class="opta-forum-contents project-contents">
			<section class="collaborators">
				<h2 class="collaborators-header">Collaborators</h2>
				<ul class="collaborators-list">
					<li>
						<a
							href="https://www.linkedin.com/in/liam-cody-75115042/"
							target="_blank"
							rel="noopener"
							referrerpolicy="no-referrer-when-downgrade"
						>
							• Liam Cody, Pro Solutions Team Lead - APAC & Americas
						</a>
					</li>
					<li>
						<a
							href="https://www.linkedin.com/in/nicholasgerver/"
							target="_blank"
							rel="noopener"
							referrerpolicy="no-referrer-when-downgrade"
						>
							• Nicholas Gerver, Football Analyst & Contributor @ A-League Apart
						</a>
					</li>
				</ul>
			</section>
			<section class="background">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="background-header">Background</h2>
				<p>
					Opta Forum is one of football/soccer's biggest technology conferences, hosted by football
					data company Stats Perform. It is where the biggest and brightest minds in football/soccer
					analytics gather and exchange ideas.
				</p>
				<p>
					In 2022, I was encouraged to submit a topic to the 2023 Opta Forum and representing the
					Asia Pacific region to present my research at the conference. After discussing with
					several Australia-based and Southeast Asia-based football coaches, I landed on
					<b>channel runs</b> as my research topic due to the lack of research done, lack of acknowledgement,
					and natural assumptions about the channel.
				</p>
			</section>
			<section class="research">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="research-header">Research</h2>
				<h3>Challenges</h3>
				<p>
					What is a channel and why is it important from a data and coaching perspective? How can
					channels be differentiated from the half-spaces?
				</p>
				<p>
					Unlike half-spaces, which are static vertical zones on the pitch, channels are dynamic
					zones that are created based on the positioning of the centre-back and full-back. Channels
					can be overlapped with half-spaces if the centre-back and full-back are positioned near or
					inside one of the two half-spaces.
				</p>
				<p>
					Due to little attention and research done on channels, the concept remained niche outside
					of top teams, where players were more conditioned and had more training drills done to
					reinforce channel runs. Some players also made channel runs unconditionally without
					yielding significant results due to a lack of acknowledgement from teammates.
				</p>
				<Divider {...mutedDivider} thickness={'1px'} />
				<h3>Results</h3>
				<p>
					Using Opta's anonymised tracking data from Ligue 1's 2021/22 season, I identified one
					outlying team who frequently made more channel runs per match than the rest of the league,
					while the rest of the league maintained a consistent average number of channel runs across
					the season. At the time of the research, it reinforced the niche nature of channel runs
					and how only very few teams have adopted channel runs as an integral part of their
					tactics.
				</p>
				<Divider {...mutedDivider} thickness={'1px'} />
				<h3>Constraints</h3>
				<ul class="constraints-list">
					<li>
						<p>
							• Unable to fully utilise the provided dataset due to performance and runtime issues.
						</p>
					</li>
					<li>
						<p>
							• Vague definition and detection method still left many unsuitable cases covered in
							the dataset.
						</p>
					</li>
					<li>
						<p>
							• Lack of experience handling tracking data when the research was conducted limited
							the number of executable ideas.
						</p>
					</li>
					<li><p>• Time constraints limited how deep the research was conducted.</p></li>
				</ul>
			</section>
			<section class="effects">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="effects-header">Effects</h2>
				<div class="opta-forum-effects project-effects">
					<a
						href="https://www.nytimes.com/athletic/7431690/2026/07/12/the-most-effective-attacking-run-at-this-world-cup-and-why-it-works-so-well/"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						<img
							src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/the_athletic_channel_runs.png"
							alt="An article from The Athletic, titled 'The most effective attacking run at this World Cup and why it works so well'"
						/>
					</a>
					<a
						href="https://www.fifatrainingcentre.com/en/game/tournaments/fu17wc/2025/inner-channel-runs-the-best-attacking-run-in-football.php"
						target="_blank"
						rel="noopener"
						referrerpolicy="no-referrer-when-downgrade"
					>
						<img
							src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/fifa_channel_runs.png"
							alt="An article from FIFA Training Centre, titled 'Inner channel runs: The best attacking run in football'"
						/>
					</a>
				</div>
				<p>
					A few years on from this project, channel runs have received more attention among football
					coaches and players, along with more research done on how players and teams can utilise
					channel runs to its maximum potential. FIFA's own technical observation and research team
					have published articles regarding channel runs being used at youth tournaments such as the
					2025 U17 World Cup and highlighted how channel run is one of the best attacking runs in
					football. During the 2026 men's World Cup, The Athletic have also highlighted how top
					national teams such as England, Spain, and France used channel runs to get past
					opposition's defensive block.
				</p>
			</section>
		</div>
	</div>
</Expander>

<style>
	.presentation-button {
		height: fit-content;
		display: flex;
		flex-direction: row;
		justify-content: center;
	}

	.presentation-button button {
		display: flex;
		flex-direction: row;
		gap: 0.2rem;
		padding: 0.5rem 0.8rem;
		color: #0a002b;
		background-color: #bb9af7;
		border-radius: 10px;
		cursor: pointer;
	}

	.presentation-button span {
		margin-top: 0.2rem;
		font-size: 1.5rem;
	}
</style>
